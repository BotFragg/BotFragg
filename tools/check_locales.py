"""Check Fluent catalogs, source message IDs, and translated placeholders."""

from __future__ import annotations

import ast as python_ast
import re
import sys
from collections.abc import Iterable
from pathlib import Path

import discord
from fluent.runtime import FluentBundle, FluentResource
from fluent.syntax import FluentParser, ast


ROOT = Path(__file__).resolve().parents[1]
LOCALES = ROOT / "locales"
MESSAGE_ID = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)+$")
PLACEHOLDER = re.compile(r"\{\s*\$([a-zA-Z][a-zA-Z0-9_-]*)")
PREFIXES = {
    "account",
    "accounts",
    "alert",
    "alerts",
    "balance",
    "battlepass",
    "botinfo",
    "bundles",
    "command",
    "common",
    "component",
    "deletedata",
    "dev",
    "donate",
    "error",
    "group",
    "help",
    "join",
    "link",
    "links",
    "loadout",
    "login",
    "logout",
    "mission",
    "missions",
    "moderation",
    "option",
    "penalties",
    "ping",
    "profile",
    "setting",
    "settings",
    "shard",
    "shop",
    "skin",
    "staff",
    "status",
    "test",
    "vote",
}
DYNAMIC_MESSAGE_IDS = {
    "error-riot-services-unavailable",
    "login-account-already-linked",
    "login-account-details-missing",
    "login-account-details-unavailable",
    "login-attempt-expired",
    "login-code-missing",
    "login-code-rejected",
    "login-failed",
    "login-nonce-mismatch",
    "login-token-no-account",
    "penalties-effect-delayed-penalty",
    "penalties-effect-game-ban",
    "penalties-effect-queue-delay",
    "penalties-effect-queue-restriction",
    "penalties-effect-ranked-rating-penalty",
    "penalties-effect-riot-restriction",
    "penalties-effect-riot-notification",
    "penalties-effect-xp-multiplier",
    "penalties-effect-premier-restriction",
    "penalties-effect-warning",
}


def catalog(path: Path) -> dict[str, str]:
    """Parse one Fluent catalog and return its message source for placeholder checks."""
    source = path.read_text(encoding="utf-8")
    resource = FluentParser().parse(source)
    entries: dict[str, str] = {}
    errors = []
    for entry in resource.body:
        if isinstance(entry, ast.Junk):
            line = source[: entry.span.start].count("\n") + 1
            errors.append(f"invalid Fluent syntax near line {line}")
        elif isinstance(entry, ast.Message):
            message_id = entry.id.name
            if message_id in entries:
                errors.append(f"duplicate message ID {message_id!r}")
            entries[message_id] = source[entry.span.start : entry.span.end]
    if errors:
        raise ValueError("; ".join(errors))
    return entries


def source_message_ids() -> set[str]:
    """Find literal localization IDs in command, component, and bot source."""
    paths = [
        ROOT / "src" / "bot.py",
        ROOT / "src" / "localization.py",
        ROOT / "src" / "services" / "auth.py",
    ]
    paths.extend((ROOT / "src" / "cogs").rglob("*.py"))
    paths.extend((ROOT / "src" / "views").rglob("*.py"))
    ids = set(DYNAMIC_MESSAGE_IDS)
    for path in paths:
        tree = python_ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in python_ast.walk(tree):
            if (
                isinstance(node, python_ast.Constant)
                and isinstance(node.value, str)
                and MESSAGE_ID.fullmatch(node.value)
                and node.value.partition("-")[0] in PREFIXES
            ):
                ids.add(node.value)
    return ids


def source_message_variables() -> dict[str, set[str]]:
    """Return the named arguments supplied at each literal translation call."""
    variables: dict[str, set[str]] = {
        message_id: set() for message_id in DYNAMIC_MESSAGE_IDS
    }

    def literal(node: python_ast.expr | None) -> str | None:
        return (
            node.value
            if isinstance(node, python_ast.Constant) and isinstance(node.value, str)
            else None
        )

    def dictionary_keys(node: python_ast.expr | None) -> set[str]:
        if not isinstance(node, python_ast.Dict):
            return set()
        return {
            key.value
            for key in node.keys
            if isinstance(key, python_ast.Constant) and isinstance(key.value, str)
        }

    for path in (ROOT / "src").rglob("*.py"):
        tree = python_ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
        for node in python_ast.walk(tree):
            if not isinstance(node, python_ast.Call):
                continue
            function = node.func
            name = (
                function.id
                if isinstance(function, python_ast.Name)
                else function.attr
                if isinstance(function, python_ast.Attribute)
                else ""
            )
            key = None
            supplied = {item.arg for item in node.keywords if item.arg is not None}
            if name == "locale_str":
                key = next(
                    (
                        literal(item.value)
                        for item in node.keywords
                        if item.arg == "key"
                    ),
                    None,
                )
                supplied = set()
            elif name in {"translated", "error", "text"} and len(node.args) > 1:
                key = literal(node.args[1])
            elif name == "localized_embed":
                key = literal(node.args[1]) if len(node.args) > 1 else None
                description_args = next(
                    (
                        item.value
                        for item in node.keywords
                        if item.arg == "description_args"
                    ),
                    None,
                )
                if key:
                    supplied = dictionary_keys(description_args)
            if key:
                if name == "localized_embed":
                    title_key = next(
                        (
                            literal(item.value)
                            for item in node.keywords
                            if item.arg == "title_key"
                        ),
                        None,
                    )
                    title_args = next(
                        (
                            item.value
                            for item in node.keywords
                            if item.arg == "title_args"
                        ),
                        None,
                    )
                    if title_key:
                        supplied_title = dictionary_keys(title_args)
                        previous = variables.setdefault(title_key, supplied_title)
                        if previous != supplied_title:
                            raise ValueError(
                                f"Inconsistent arguments for {title_key!r}"
                            )
                previous = variables.setdefault(key, supplied)
                if previous != supplied:
                    raise ValueError(f"Inconsistent arguments for {key!r}")
    return variables


def source_command_names() -> dict[str, list[tuple[str, str | None]]]:
    """Collect sibling command/group names from their registration declarations."""
    scopes: dict[str, list[tuple[str, str | None]]] = {}
    for path in (ROOT / "src" / "cogs").rglob("*.py"):
        tree = python_ast.parse(path.read_text(encoding="utf-8"))
        for node in python_ast.walk(tree):
            if not isinstance(node, python_ast.Call) or not isinstance(
                node.func, python_ast.Attribute
            ):
                continue
            if node.func.attr not in {"command", "Group"}:
                continue
            name = next((kw.value for kw in node.keywords if kw.arg == "name"), None)
            key = None
            if isinstance(name, python_ast.Call):
                key = next(
                    (
                        kw.value.value
                        for kw in name.keywords
                        if kw.arg == "key" and isinstance(kw.value, python_ast.Constant)
                    ),
                    None,
                )
                name = name.args[0] if name.args else None
            if not isinstance(name, python_ast.Constant) or not isinstance(
                name.value, str
            ):
                continue
            parent = python_ast.unparse(node.func.value)
            scope = "root" if parent == "app_commands" else f"{path}:{parent}"
            scopes.setdefault(scope, []).append((name.value, key))
    return scopes


def command_name_errors(
    path: Path, scopes: dict[str, list[tuple[str, str | None]]]
) -> list[str]:
    """Reject localized sibling collisions before a Discord command sync."""
    bundle = FluentBundle([path.parent.name], use_isolating=False)
    bundle.add_resource(FluentResource(path.read_text(encoding="utf-8")))
    errors = []
    for scope, names in scopes.items():
        seen: set[str] = set()
        for default, key in names:
            message = (
                bundle.get_message(key) if key and bundle.has_message(key) else None
            )
            name = (
                bundle.format_pattern(message.value)[0]
                if message and message.value
                else default
            )
            if name in seen:
                errors.append(
                    f"{path.parent.name}:{scope} duplicate command name {name!r}"
                )
            seen.add(name)
    return errors


# Discord rejects command names outside this rule, and over-long descriptions,
# with a 400 at sync time. The extra ranges are Thai and Devanagari combining
# marks, which Discord allows but Python's \w does not match.
DISCORD_NAME = re.compile(
    r"^[-_\w\u0e31-\u0e3a\u0e47-\u0e4e"
    r"\u0900-\u0903\u093a\u093b\u093c\u093e\u093f\u0940-\u094f"
    r"\u0955\u0956\u0957\u0962\u0963]{1,32}$"
)


def catalog_limit_errors(path: Path, message_ids: Iterable[str]) -> list[str]:
    """Reject localized command metadata Discord would refuse during sync."""
    bundle = FluentBundle([path.parent.name], use_isolating=False)
    bundle.add_resource(FluentResource(path.read_text(encoding="utf-8")))
    errors = []
    for message_id in message_ids:
        prefix, _, suffix = message_id.rpartition("-")
        if prefix.split("-")[0] not in {"command", "group", "option"}:
            continue
        if suffix not in {"name", "description"} or not bundle.has_message(message_id):
            continue
        message = bundle.get_message(message_id)
        raw = bundle.format_pattern(message.value)[0] if message.value else ""
        text = raw.strip()
        if suffix == "name" and (raw != raw.lower() or not DISCORD_NAME.fullmatch(raw)):
            errors.append(
                f"{path.parent.name}:{message_id} is not a valid command name"
            )
        elif suffix == "description" and not 1 <= len(text) <= 100:
            errors.append(
                f"{path.parent.name}:{message_id} exceeds the description limit"
            )
    return errors


def missing_locale_codes(catalogs: list[Path], supported: set[str]) -> list[str]:
    """Return supported Discord locale codes that have no catalog file."""
    return sorted(supported - {path.parent.name for path in catalogs})


def main() -> int:
    """Validate all supported locale files against the English source catalog."""
    english_path = LOCALES / "en-US" / "messages.ftl"
    if not english_path.is_file():
        print(f"Missing English catalog: {english_path.relative_to(ROOT)}")
        return 1
    try:
        english = catalog(english_path)
    except (OSError, ValueError) as exc:
        print(f"Invalid English catalog: {exc}")
        return 1

    missing = sorted(source_message_ids() - english.keys())
    if missing:
        print("Missing English message IDs:")
        for message_id in missing:
            print(f"  {message_id}")
        return 1

    source_variables = source_message_variables()
    for message_id, supplied in source_variables.items():
        if message_id not in english:
            continue
        catalog_variables = set(PLACEHOLDER.findall(english[message_id]))
        if catalog_variables != supplied:
            print(
                f"en-US:{message_id} placeholders differ: "
                f"expected source arguments {sorted(supplied)}, "
                f"found {sorted(catalog_variables)}"
            )
            return 1

    supported = {locale.value for locale in discord.Locale}
    for directory in (path for path in LOCALES.iterdir() if path.is_dir()):
        if directory.name not in supported:
            print(f"Unsupported Discord locale directory: {directory.name}")
            return 1
        if not (directory / "messages.ftl").is_file():
            print(f"Missing catalog file in locale directory: {directory.name}")
            return 1
    catalogs = list(LOCALES.glob("*/messages.ftl"))
    missing_locales = missing_locale_codes(catalogs, supported)
    if missing_locales:
        print(f"Missing catalogs for: {', '.join(missing_locales)}")
        return 1
    command_scopes = source_command_names()
    for path in catalogs:
        locale = path.parent.name
        if locale not in supported:
            print(f"Unsupported Discord locale directory: {locale}")
            return 1
        try:
            translated = catalog(path)
        except (OSError, ValueError) as exc:
            print(f"Invalid {locale} catalog: {exc}")
            return 1
        errors = command_name_errors(path, command_scopes) + catalog_limit_errors(
            path, translated
        )
        if errors:
            print("\n".join(errors))
            return 1
        if path == english_path:
            continue
        unknown = sorted(translated.keys() - english.keys())
        if unknown:
            print(f"{locale} contains unknown message IDs: {', '.join(unknown)}")
            return 1
        for message_id, text in translated.items():
            source_variables = set(PLACEHOLDER.findall(english[message_id]))
            translated_variables = set(PLACEHOLDER.findall(text))
            if source_variables != translated_variables:
                print(
                    f"{locale}:{message_id} placeholders differ: "
                    f"expected {sorted(source_variables)}, got {sorted(translated_variables)}"
                )
                return 1

    print(f"Validated {len(catalogs)} Discord locale catalog(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

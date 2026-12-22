"""Inspect one generated Capo client or service type without making AWS requests.

It reads the capo-<service> package installed in the Python that runs it.
"""

import argparse
import ast
import html
import importlib
import inspect
import pkgutil
import re
import sys
import typing
from collections.abc import Container, Iterable
from difflib import get_close_matches
from types import SimpleNamespace, UnionType


def short(tp: object, *, full: bool = False) -> str:
    """Format annotations structurally. A dot inside a Literal is data."""
    if isinstance(tp, typing.ForwardRef):
        tp = tp.__forward_arg__
    if isinstance(tp, str):
        # Generated forward references are qualified service names or containers of them.
        return re.sub(
            r"\b(?:capo_\w+\.types\.\w+|typing(?:_extensions)?|collections\.abc)\.",
            "",
            tp,
        )
    if tp is type(None) or tp is None:
        return "None"
    if tp is Ellipsis:
        return "..."
    origin, args = typing.get_origin(tp), typing.get_args(tp)
    if origin is typing.Literal:
        values = ", ".join(map(repr, args))
        return f"Literal[{values}]" if full or len(values) < 60 else "Literal[...]"
    if origin in (typing.Union, UnionType):
        return " | ".join(short(arg, full=full) for arg in args)
    if origin and args:
        return f"{short(origin)}[{', '.join(short(arg, full=full) for arg in args)}]"
    name = getattr(tp, "__name__", None)
    module = getattr(tp, "__module__", "")
    if (
        name
        and module
        and module not in ("builtins", "typing", "typing_extensions", "collections.abc")
    ):
        if not re.match(r"capo_\w+\.types\.", module):
            return f"{module}.{name}"
    return name or str(tp)


def typed(
    name: str, declared: object, resolved: object, *, optional_key: bool = False
) -> str:
    left, right = short(declared), short(resolved)
    if optional_key and not left.startswith("NotRequired["):
        left = f"NotRequired[{left}]"
    return f"{name}: {left}" + (
        "" if left in (right, f"NotRequired[{right}]") else f" = {right}"
    )


def print_structures(tp: typing.Any, ns: dict) -> None:
    """Follow wrappers only. Never expand a field's own structures."""
    if not hasattr(tp, "__required_keys__"):
        if typing.get_origin(tp) is not typing.Literal:
            for inner in typing.get_args(tp):
                print_structures(inner, ns)
        return
    resolved = typing.get_type_hints(tp, localns=ns)
    print(f"\n{short(tp)}:")
    for name, declared in tp.__annotations__.items():
        print(
            " ",
            typed(
                name,
                declared,
                resolved[name],
                optional_key=name in tp.__optional_keys__,
            ),
        )


class TypeModules:
    """Load only the modules referenced by hints such as capo_s3.types.bucket_name.BucketName."""

    def __init__(self, prefix: str):
        self._prefix = prefix

    def __getattr__(self, name: str):
        return importlib.import_module(f"{self._prefix}.{name}")


def resolve(annotations: dict, globals_: dict, ns: dict) -> dict:
    """Resolve forward references, including those nested in collection aliases."""
    holder = type("_", (), {"__annotations__": annotations})
    return typing.get_type_hints(holder, globalns=globals_, localns=ns)


def field_doc(mod: object, type_name: str, field: str) -> str | None:
    """A field's documentation: the string that follows it in the class body."""
    try:
        tree = ast.parse(inspect.getsource(mod))
    except (OSError, TypeError, SyntaxError):
        return None
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == type_name:
            for stmt, after in zip(node.body, node.body[1:]):
                if (
                    isinstance(stmt, ast.AnnAssign)
                    and isinstance(stmt.target, ast.Name)
                    and stmt.target.id == field
                    and isinstance(after, ast.Expr)
                    and isinstance(after.value, ast.Constant)
                    and isinstance(after.value.value, str)
                ):
                    return after.value.value.strip()
    return None


def show_type(query: str, prefix: str, ns: dict, field: str | None = None) -> None:
    path, _, name = query.rpartition(".")
    if not name.isidentifier() or name.startswith("_") or query.startswith("."):
        raise ValueError(f"invalid type name {query!r}")
    types = importlib.import_module(prefix)
    found = []
    for info in pkgutil.iter_modules(types.__path__, prefix + "."):
        if path and info.name != path:
            continue
        mod = importlib.import_module(info.name)
        if name not in vars(mod):
            continue
        value = vars(mod)[name]
        # Generated TypeAlias declarations and locally defined classes, never incidental imports.
        if name in getattr(mod, "__annotations__", {}) or (
            inspect.isclass(value) and value.__module__ == mod.__name__
        ):
            found.append(mod)
    if not found:
        raise ValueError(f"no type {query!r} in {prefix}")
    if len(found) > 1:
        raise ValueError(
            "ambiguous type, use one of "
            + ", ".join(f"{m.__name__}.{name}" for m in found)
        )
    mod = found[0]
    resolved = resolve({"value": vars(mod)[name]}, vars(mod), ns)["value"]
    if field is not None:
        if not hasattr(resolved, "__required_keys__"):
            raise ValueError(f"{name} is not a structure, so it has no fields")
        check_name("field", field, resolved.__annotations__)
    print(f"{mod.__name__}.{name}")
    if field is not None:
        hints = typing.get_type_hints(resolved, localns=ns)
        optional = field in resolved.__optional_keys__
        print(typed(field, resolved.__annotations__[field], hints[field], optional_key=optional))
        print()
        print(field_doc(mod, name, field) or "(not documented, or the source is not available)")
        return
    if not hasattr(resolved, "__required_keys__"):
        print(f"{name} = {short(resolved, full=True)}")
    print_structures(resolved, ns)


def split(
    doc: str, parameters: Container[str]
) -> tuple[str, dict[str, str], dict[str, str]]:
    """Read Capo's Google-style entries with or without a parenthesized type."""
    description, docs, errors = [], {}, {}
    section = last = ""
    for line in doc.splitlines():
        if line in ("Args:", "Raises:", "Returns:", "Yields:", "Examples:"):
            section, last = line, ""
        elif not section:
            description.append(line)
        elif section in ("Args:", "Raises:"):
            entries = docs if section == "Args:" else errors
            entry = re.fullmatch(r"    ([\w.]+)(?: \(.*?\))?(?::[ \t]*(.*))?", line)
            if entry and (
                entry[1] in parameters
                if section == "Args:"
                else "." in entry[1] or entry[1].endswith("Error")
            ):
                last = entry[1]
                entries[last] = entry[2] or ""
            elif last:
                entries[last] += "\n" + line.strip()
    return "\n".join(description).strip(), docs, errors


def summary(text: str) -> str:
    main = re.sub(r"<(important|note)>.*?</\1>", " ", text, flags=re.DOTALL)
    plain = " ".join(
        html.unescape(re.sub(r"<[^>]+>", " ", main.strip() or text)).split()
    )
    sentence = re.match(r".*?[.!?](?= |$)", plain)
    line = sentence[0] if sentence else plain
    return line if len(line) <= 300 else line[:299] + "…"


def check_name(kind: str, name: str, choices: Iterable[str]) -> None:
    choices = list(choices)
    if name not in choices:
        near = get_close_matches(name, choices, n=3)
        raise ValueError(
            f"unknown {kind} {name!r}" + (f". Try {', '.join(near)}" if near else "")
        )


def run(opts: argparse.Namespace) -> None:
    if not opts.service:
        # Importable packages, so a checkout on PYTHONPATH counts like an installed one.
        names = sorted(
            {
                info.name.removeprefix("capo_").replace("_", "-")
                for info in pkgutil.iter_modules()
                if info.ispkg and info.name.startswith("capo_")
            }
        )
        print(f"capo packages available to {sys.executable}:")
        for name in names:
            print(" ", name)
        if not names:
            print("  (none)")
        return
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", opts.service):
        raise ValueError("use a service name, e.g. s3 or route-53")
    # The service s3-tables is the distribution capo-s3-tables and the package capo_s3_tables.
    package = "capo_" + opts.service.replace("-", "_")
    try:
        module = importlib.import_module(package)
    except ModuleNotFoundError as exc:
        if exc.name != package:
            raise
        raise ValueError(
            f"{package} is not installed in {sys.executable}. Install capo-{opts.service}"
            " there, or run this script with the Python of the environment that has it"
        ) from None
    prefix = package + ".types"
    scope = SimpleNamespace(**vars(module))
    scope.types = TypeModules(prefix)
    ns = {package: scope}
    if opts.type:
        return show_type(opts.type, prefix, ns, opts.field)

    clients = [
        cls
        for name, cls in vars(module).items()
        if name.endswith("Client")
        and name.startswith("Async") == opts.use_async
        and inspect.isclass(cls)
    ]
    if len(clients) != 1:
        raise ValueError(
            f"expected one {'async' if opts.use_async else 'sync'} client in {package}"
        )
    client = clients[0]
    methods = {
        n: m
        for n, m in vars(client).items()
        if not n.startswith("_") and inspect.isfunction(m)
    }
    if not opts.operation:
        print(client.__name__)
        for name in methods:
            print(" ", name)
        return

    try:
        check_name("method", opts.operation, methods)
    except ValueError as exc:
        raise ValueError(
            f"{exc}. Looked in {client.__name__} from {module.__file__}, with {sys.executable}"
        ) from None
    method = methods[opts.operation]
    doc = inspect.getdoc(method) or ""
    if opts.full:
        print(doc or "(no docstring)")
        return
    sig = inspect.signature(method)
    description, docs, errors = split(doc, sig.parameters)
    if opts.description:
        print(description or "(no description)")
        return
    if opts.raises:
        for name, text in errors.items():
            print(f"{name}: {text.strip()}")
        if not errors:
            print("(no documented errors)")
        return

    params = {k: v for k, v in sig.parameters.items() if k != "self"}
    if opts.arg:
        check_name("argument", opts.arg, params)
    annotations = dict(method.__annotations__)
    if opts.arg or opts.returns:
        key = opts.arg or "return"
        annotations = {key: annotations[key]} if key in annotations else {}
    else:
        annotations.pop("config_overrides", None)
    hints = resolve(annotations, inspect.unwrap(method).__globals__, ns)

    def arg_line(name: str) -> str:
        param = params[name]
        status = "required" if param.default is param.empty else "optional"
        if param.default is not param.empty and param.default is not None:
            status += f", default {param.default!r}"
        if opts.arg and param.kind == param.KEYWORD_ONLY:
            status += ", keyword-only"
        if param.kind == param.POSITIONAL_ONLY:
            status += ", positional-only"
        if name not in hints:
            return f"{name}: (unannotated), {status}"
        return f"{typed(name, param.annotation, hints[name])}, {status}"

    if opts.arg:
        print(arg_line(opts.arg))
        print()
        print(docs.get(opts.arg, "").strip() or "(not documented)")
        print_structures(hints.get(opts.arg), ns)
        return
    result = "Returns: (unannotated)"
    if "return" in hints:
        result = typed("Returns", sig.return_annotation, hints["return"])
    # How to call it, which a Generator return annotation alone does not say.
    inner = inspect.unwrap(method)
    is_async = inspect.iscoroutinefunction(inner) or inspect.isasyncgenfunction(inner)
    if not (inspect.isgeneratorfunction(inner) or inspect.isasyncgenfunction(inner)):
        style = "await" if is_async else "plain call"
    elif inner is not method:  # wrapped by contextmanager or asynccontextmanager
        style = "async with" if is_async else "with"
    else:
        style = "async for" if is_async else "for"
    call = f"Call: {style}"
    if opts.returns:
        print(call)
        print(result)
        print_structures(hints.get("return"), ns)
        return
    print(f"{client.__name__}.{opts.operation}")
    print(call)
    print(summary(description) or "(no description)")
    print("\nArgs:")
    keyword_only = False
    for name, param in params.items():
        if name == "config_overrides":
            continue
        if param.kind == param.KEYWORD_ONLY and not keyword_only:
            print("  *  (keyword-only below)")
            keyword_only = True
        print(" ", arg_line(name))
    print("\n" + result)
    print(
        "Raises:",
        ", ".join(name.rsplit(".", 1)[-1] for name in errors) or "(none documented)",
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument(
        "service",
        nargs="?",
        help="service name, e.g. s3 or route-53; omit to list the installed ones",
    )
    parser.add_argument(
        "operation", nargs="?", help="client method, omit to list methods"
    )
    parser.add_argument(
        "--async",
        dest="use_async",
        action="store_true",
        help="inspect the async client",
    )
    part = parser.add_mutually_exclusive_group()
    part.add_argument(
        "--type", metavar="NAME", help="service type name or fully qualified path"
    )
    parser.add_argument(
        "--field", metavar="NAME", help="with --type: one field's type and documentation"
    )
    part.add_argument(
        "--arg", metavar="NAME", help="argument type, documentation and fields"
    )
    part.add_argument("--returns", action="store_true", help="return type and fields")
    part.add_argument("--raises", action="store_true", help="documented errors")
    part.add_argument(
        "--description", action="store_true", help="full operation description"
    )
    part.add_argument("--full", action="store_true", help="complete cleaned docstring")
    opts = parser.parse_args()
    if not opts.service and (opts.type is not None or opts.use_async):
        parser.error("this option requires a service")
    if opts.type is not None and (
        not opts.type or opts.operation is not None or opts.use_async
    ):
        parser.error("use SERVICE --type NAME on its own")
    if opts.field is not None and (not opts.field or opts.type is None):
        parser.error("use --field NAME together with --type NAME")
    if opts.arg == "" or opts.operation == "":
        parser.error("provide a nonempty name")
    if not opts.operation and (
        opts.arg or opts.returns or opts.raises or opts.description or opts.full
    ):
        parser.error("this option requires an operation")
    try:
        run(opts)
    except (ValueError, NameError, ImportError, AttributeError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()

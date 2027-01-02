"""Generated from Smithy shape ``com.amazonaws.neptune#ParametersList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.parameter

ParametersList: TypeAlias = list["capo_neptune.types.parameter.Parameter"]


# --- awsQuery ser/de ---
def _serialize_query(
    value: ParametersList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_neptune.types.parameter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_neptune.types.parameter._serialize_query(
            item, pairs, f"{prefix}.Parameter.{n}"
        )


def _deserialize_query(el: Element) -> ParametersList:
    import capo_neptune.types.parameter

    out: ParametersList = []
    for child in el.findall("Parameter"):
        out.append(capo_neptune.types.parameter._deserialize_query(child))
    return out


def _serialize_query_flat(
    value: ParametersList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    import capo_neptune.types.parameter

    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        capo_neptune.types.parameter._serialize_query(item, pairs, f"{prefix}.{n}")


def _deserialize_query_flat(parent: Element, tag: str) -> ParametersList:
    import capo_neptune.types.parameter

    out: ParametersList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.parameter._deserialize_query(child))
    return out

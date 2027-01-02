"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#VersionLabelsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.version_label

VersionLabelsList: TypeAlias = list[
    "capo_elastic_beanstalk.types.version_label.VersionLabel"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: VersionLabelsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _deserialize_query(el: Element) -> VersionLabelsList:
    out: VersionLabelsList = []
    for child in el.findall("member"):
        out.append(str(child.text or ""))
    return out


def _serialize_query_flat(
    value: VersionLabelsList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_query_flat(parent: Element, tag: str) -> VersionLabelsList:
    out: VersionLabelsList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out

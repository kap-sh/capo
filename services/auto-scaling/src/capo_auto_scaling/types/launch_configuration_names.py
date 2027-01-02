"""Generated from Smithy shape ``com.amazonaws.autoscaling#LaunchConfigurationNames``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_auto_scaling.types.xml_string_max_len255

LaunchConfigurationNames: TypeAlias = list[
    "capo_auto_scaling.types.xml_string_max_len255.XmlStringMaxLen255"
]


# --- awsQuery ser/de ---
def _serialize_query(
    value: LaunchConfigurationNames, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.member.{n}", str(item)))


def _serialize_query_flat(
    value: LaunchConfigurationNames, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        pairs.append((prefix, ""))
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))

"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#DisassociateEnvironmentOperationsRoleMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.environment_name


class DisassociateEnvironmentOperationsRoleMessage(TypedDict, closed=True):
    environment_name: "capo_elastic_beanstalk.types.environment_name.EnvironmentName"
    """<p>The name of the environment from which to disassociate the operations role.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DisassociateEnvironmentOperationsRoleMessage,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    pairs.append((f"{key_prefix}EnvironmentName", str(value["environment_name"])))

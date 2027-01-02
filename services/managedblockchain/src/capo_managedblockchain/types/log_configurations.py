"""Generated from Smithy shape ``com.amazonaws.managedblockchain#LogConfigurations``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.log_configuration


class LogConfigurations(TypedDict, closed=True):
    cloudwatch: NotRequired[
        "capo_managedblockchain.types.log_configuration.LogConfiguration"
    ]
    """<p>Parameters for publishing logs to Amazon CloudWatch Logs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LogConfigurations) -> dict:
    out: dict = {}
    if "cloudwatch" in value:
        import capo_managedblockchain.types.log_configuration

        out["Cloudwatch"] = (
            capo_managedblockchain.types.log_configuration._serialize_json(
                value["cloudwatch"]
            )
        )
    return out


def _deserialize_json(data: dict) -> LogConfigurations:
    out: LogConfigurations = {}  # type: ignore[typeddict-item]
    if data.get("Cloudwatch") is not None:
        import capo_managedblockchain.types.log_configuration

        out["cloudwatch"] = (
            capo_managedblockchain.types.log_configuration._deserialize_json(
                data["Cloudwatch"]
            )
        )
    return out

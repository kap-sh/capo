"""Generated from Smithy shape ``com.amazonaws.workspaces#StartAgenticAccountSetupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_workspaces.errors import DeserializationError

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_account_setup


class StartAgenticAccountSetupResult(TypedDict, closed=True):
    agentic_account_setup: (
        "capo_workspaces.types.agentic_account_setup.AgenticAccountSetup"
    )
    """<p>The agentic account setup.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: StartAgenticAccountSetupResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_account_setup

    out["AgenticAccountSetup"] = (
        capo_workspaces.types.agentic_account_setup.serialize_aws_json_1_1(
            value["agentic_account_setup"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> StartAgenticAccountSetupResult:
    out: StartAgenticAccountSetupResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticAccountSetup") is not None:
        import capo_workspaces.types.agentic_account_setup

        out["agentic_account_setup"] = (
            capo_workspaces.types.agentic_account_setup.deserialize_aws_json_1_1(
                data["AgenticAccountSetup"]
            )
        )
    else:
        raise DeserializationError(
            "StartAgenticAccountSetupResult.agentic_account_setup required"
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: StartAgenticAccountSetupResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_account_setup

    out["AgenticAccountSetup"] = (
        capo_workspaces.types.agentic_account_setup.serialize_cbor(
            value["agentic_account_setup"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> StartAgenticAccountSetupResult:
    out: StartAgenticAccountSetupResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticAccountSetup") is not None:
        import capo_workspaces.types.agentic_account_setup

        out["agentic_account_setup"] = (
            capo_workspaces.types.agentic_account_setup.deserialize_cbor(
                data["AgenticAccountSetup"]
            )
        )
    else:
        raise DeserializationError(
            "StartAgenticAccountSetupResult.agentic_account_setup required"
        )
    return out

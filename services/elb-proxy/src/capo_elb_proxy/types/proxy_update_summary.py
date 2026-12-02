"""Generated from Smithy shape ``com.amazonaws.elbproxy#ProxyUpdateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_elb_proxy.types.proxy_update_identifier
    import capo_elb_proxy.types.proxy_update_propagation_status
    import capo_elb_proxy.types.proxy_update_type
    import capo_elb_proxy.types.proxy_update_validation_status


class ProxyUpdateSummary(TypedDict, closed=True):
    update_id: "capo_elb_proxy.types.proxy_update_identifier.ProxyUpdateIdentifier"
    """The ID of the update."""
    type: "capo_elb_proxy.types.proxy_update_type.ProxyUpdateType"
    """The type of the update."""
    validation_status: "capo_elb_proxy.types.proxy_update_validation_status.ProxyUpdateValidationStatus"
    """Whether the configuration submitted with the update works."""
    propagation_status: "capo_elb_proxy.types.proxy_update_propagation_status.ProxyUpdatePropagationStatus"
    """Whether the configuration submitted with the update was applied to all proxy nodes."""
    submitted_at: "datetime.datetime"
    """The date and time that the update was submitted."""
    validated_at: NotRequired["datetime.datetime"]
    """The date and time that the update was first successfully applied to a proxy node. This value is absent until the update is valid."""
    completed_at: NotRequired["datetime.datetime"]
    """The date and time that the update's propagation status became `complete`, `failed`, or `cancelled`. This value is absent while the update is `in-progress` or `skipped`."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ProxyUpdateSummary) -> dict:
    out: dict = {}
    out["updateId"] = value["update_id"]
    import capo_elb_proxy.types.proxy_update_type

    out["type"] = capo_elb_proxy.types.proxy_update_type.serialize_cbor(value["type"])
    import capo_elb_proxy.types.proxy_update_validation_status

    out["validationStatus"] = (
        capo_elb_proxy.types.proxy_update_validation_status.serialize_cbor(
            value["validation_status"]
        )
    )
    import capo_elb_proxy.types.proxy_update_propagation_status

    out["propagationStatus"] = (
        capo_elb_proxy.types.proxy_update_propagation_status.serialize_cbor(
            value["propagation_status"]
        )
    )
    import capo_elb_proxy.types._prelude.timestamp

    out["submittedAt"] = capo_elb_proxy.types._prelude.timestamp.serialize_cbor(
        value["submitted_at"]
    )
    if "validated_at" in value:
        import capo_elb_proxy.types._prelude.timestamp

        out["validatedAt"] = capo_elb_proxy.types._prelude.timestamp.serialize_cbor(
            value["validated_at"]
        )
    if "completed_at" in value:
        import capo_elb_proxy.types._prelude.timestamp

        out["completedAt"] = capo_elb_proxy.types._prelude.timestamp.serialize_cbor(
            value["completed_at"]
        )
    return out


def deserialize_cbor(data: dict) -> ProxyUpdateSummary:
    out: ProxyUpdateSummary = {}  # type: ignore[typeddict-item]
    if data.get("updateId") is not None:
        out["update_id"] = data["updateId"]
    else:
        out["update_id"] = ""
    if data.get("type") is not None:
        import capo_elb_proxy.types.proxy_update_type

        out["type"] = capo_elb_proxy.types.proxy_update_type.deserialize_cbor(
            data["type"]
        )
    else:
        import typing

        out["type"] = typing.cast(
            "capo_elb_proxy.types.proxy_update_type.ProxyUpdateType", ""
        )
    if data.get("validationStatus") is not None:
        import capo_elb_proxy.types.proxy_update_validation_status

        out["validation_status"] = (
            capo_elb_proxy.types.proxy_update_validation_status.deserialize_cbor(
                data["validationStatus"]
            )
        )
    else:
        import typing

        out["validation_status"] = typing.cast(
            "capo_elb_proxy.types.proxy_update_validation_status.ProxyUpdateValidationStatus",
            "",
        )
    if data.get("propagationStatus") is not None:
        import capo_elb_proxy.types.proxy_update_propagation_status

        out["propagation_status"] = (
            capo_elb_proxy.types.proxy_update_propagation_status.deserialize_cbor(
                data["propagationStatus"]
            )
        )
    else:
        import typing

        out["propagation_status"] = typing.cast(
            "capo_elb_proxy.types.proxy_update_propagation_status.ProxyUpdatePropagationStatus",
            "",
        )
    if data.get("submittedAt") is not None:
        import capo_elb_proxy.types._prelude.timestamp

        out["submitted_at"] = capo_elb_proxy.types._prelude.timestamp.deserialize_cbor(
            data["submittedAt"]
        )
    else:
        import datetime

        out["submitted_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("validatedAt") is not None:
        import capo_elb_proxy.types._prelude.timestamp

        out["validated_at"] = capo_elb_proxy.types._prelude.timestamp.deserialize_cbor(
            data["validatedAt"]
        )
    if data.get("completedAt") is not None:
        import capo_elb_proxy.types._prelude.timestamp

        out["completed_at"] = capo_elb_proxy.types._prelude.timestamp.deserialize_cbor(
            data["completedAt"]
        )
    return out

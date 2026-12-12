"""Generated from Smithy shape ``com.amazonaws.interconnect#PartnerAvailabilitySearchMetadata``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_interconnect.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_interconnect.types.address
    import capo_interconnect.types.search_identifier
    import capo_interconnect.types.search_status


class PartnerAvailabilitySearchMetadata(TypedDict, closed=True):
    id: "capo_interconnect.types.search_identifier.SearchIdentifier"
    """<p>The identifier of the search.</p>"""
    status: "capo_interconnect.types.search_status.SearchStatus"
    """<p>The status of the search. Possible values:</p> <ul> <li> <p> <code>PENDING</code> – The search is running and is waiting for partners to respond.</p> </li> <li> <p> <code>COMPLETE</code> – All partners responded.</p> </li> <li> <p> <code>PARTIAL</code> – Some partners responded and some did not.</p> </li> <li> <p> <code>FAILED</code> – No partner responded.</p> </li> </ul>"""
    created_at: "datetime.datetime"
    """<p>The time the search started.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time the search was last updated.</p>"""
    address: "capo_interconnect.types.address.Address"
    """<p>The standardized <a>Address</a> that was searched.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PartnerAvailabilitySearchMetadata) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_interconnect.types.search_status

    out["status"] = capo_interconnect.types.search_status.serialize_aws_json_1_0(
        value["status"]
    )
    import capo_interconnect.types._prelude.timestamp

    out["createdAt"] = (
        capo_interconnect.types._prelude.timestamp.serialize_aws_json_1_0(
            value["created_at"]
        )
    )
    import capo_interconnect.types._prelude.timestamp

    out["updatedAt"] = (
        capo_interconnect.types._prelude.timestamp.serialize_aws_json_1_0(
            value["updated_at"]
        )
    )
    import capo_interconnect.types.address

    out["address"] = capo_interconnect.types.address.serialize_aws_json_1_0(
        value["address"]
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> PartnerAvailabilitySearchMetadata:
    out: PartnerAvailabilitySearchMetadata = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("status") is not None:
        import capo_interconnect.types.search_status

        out["status"] = capo_interconnect.types.search_status.deserialize_aws_json_1_0(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_interconnect.types.search_status.SearchStatus", ""
        )
    if data.get("createdAt") is not None:
        import capo_interconnect.types._prelude.timestamp

        out["created_at"] = (
            capo_interconnect.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["createdAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_interconnect.types._prelude.timestamp

        out["updated_at"] = (
            capo_interconnect.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["updatedAt"]
            )
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("address") is not None:
        import capo_interconnect.types.address

        out["address"] = capo_interconnect.types.address.deserialize_aws_json_1_0(
            data["address"]
        )
    else:
        raise DeserializationError("PartnerAvailabilitySearchMetadata.address required")
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PartnerAvailabilitySearchMetadata) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    import capo_interconnect.types.search_status

    out["status"] = capo_interconnect.types.search_status.serialize_cbor(
        value["status"]
    )
    import capo_interconnect.types._prelude.timestamp

    out["createdAt"] = capo_interconnect.types._prelude.timestamp.serialize_cbor(
        value["created_at"]
    )
    import capo_interconnect.types._prelude.timestamp

    out["updatedAt"] = capo_interconnect.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    import capo_interconnect.types.address

    out["address"] = capo_interconnect.types.address.serialize_cbor(value["address"])
    return out


def deserialize_cbor(data: dict) -> PartnerAvailabilitySearchMetadata:
    out: PartnerAvailabilitySearchMetadata = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("status") is not None:
        import capo_interconnect.types.search_status

        out["status"] = capo_interconnect.types.search_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_interconnect.types.search_status.SearchStatus", ""
        )
    if data.get("createdAt") is not None:
        import capo_interconnect.types._prelude.timestamp

        out["created_at"] = capo_interconnect.types._prelude.timestamp.deserialize_cbor(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_interconnect.types._prelude.timestamp

        out["updated_at"] = capo_interconnect.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("address") is not None:
        import capo_interconnect.types.address

        out["address"] = capo_interconnect.types.address.deserialize_cbor(
            data["address"]
        )
    else:
        raise DeserializationError("PartnerAvailabilitySearchMetadata.address required")
    return out


def redact_sensitive(value: PartnerAvailabilitySearchMetadata) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "address" in value:
        out["address"] = "*** Sensitive Data Redacted ***"
    return out

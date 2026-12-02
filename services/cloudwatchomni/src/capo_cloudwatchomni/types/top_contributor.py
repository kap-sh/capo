"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#TopContributor``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.contributor_dimension
    import capo_cloudwatchomni.types.contributor_name


class TopContributor(TypedDict, closed=True):
    dimension: NotRequired[
        "capo_cloudwatchomni.types.contributor_dimension.ContributorDimension"
    ]
    """The dimension this contributor is a value of."""
    name: NotRequired["capo_cloudwatchomni.types.contributor_name.ContributorName"]
    """The contributor's name."""
    share: NotRequired["float"]
    """Share attributed to this contributor, from 0.0 to 1.0. The basis differs by dimension: a tool share is a share of the anomalous excess, while an error-class or status-code share is a share of the total. The total is not on the response, so the bases cannot be reconciled — compare shares within a dimension, and do not sum across dimensions."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TopContributor) -> dict:
    out: dict = {}
    if "dimension" in value:
        out["dimension"] = value["dimension"]
    if "name" in value:
        out["name"] = value["name"]
    if "share" in value:
        out["share"] = value["share"]
    return out


def deserialize_cbor(data: dict) -> TopContributor:
    out: TopContributor = {}  # type: ignore[typeddict-item]
    if data.get("dimension") is not None:
        out["dimension"] = data["dimension"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("share") is not None:
        out["share"] = float(data["share"])
    return out


def redact_sensitive(value: TopContributor) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "name" in value:
        out["name"] = "*** Sensitive Data Redacted ***"
    return out

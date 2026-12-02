"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloFilterCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_id_filter_list
    import capo_cloudwatchomni.types.slo_name
    import capo_cloudwatchomni.types.slo_name_filter_list
    import capo_cloudwatchomni.types.slo_state_list


class SloFilterCriteria(TypedDict, closed=True):
    name_prefix: NotRequired["capo_cloudwatchomni.types.slo_name.SloName"]
    """SLOs whose name starts with this prefix. Mutually exclusive with names and ids."""
    names: NotRequired[
        "capo_cloudwatchomni.types.slo_name_filter_list.SloNameFilterList"
    ]
    """SLOs whose name exactly matches any entry. Mutually exclusive with namePrefix and ids."""
    ids: NotRequired["capo_cloudwatchomni.types.slo_id_filter_list.SloIdFilterList"]
    """SLOs whose sloId exactly matches any entry. Mutually exclusive with names and namePrefix."""
    state_value: NotRequired["capo_cloudwatchomni.types.slo_state_list.SloStateList"]
    """SLOs currently in any of these states."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: SloFilterCriteria) -> dict:
    out: dict = {}
    if "name_prefix" in value:
        out["namePrefix"] = value["name_prefix"]
    if "names" in value:
        import capo_cloudwatchomni.types.slo_name_filter_list

        out["names"] = capo_cloudwatchomni.types.slo_name_filter_list.serialize_cbor(
            value["names"]
        )
    if "ids" in value:
        import capo_cloudwatchomni.types.slo_id_filter_list

        out["ids"] = capo_cloudwatchomni.types.slo_id_filter_list.serialize_cbor(
            value["ids"]
        )
    if "state_value" in value:
        import capo_cloudwatchomni.types.slo_state_list

        out["stateValue"] = capo_cloudwatchomni.types.slo_state_list.serialize_cbor(
            value["state_value"]
        )
    return out


def deserialize_cbor(data: dict) -> SloFilterCriteria:
    out: SloFilterCriteria = {}  # type: ignore[typeddict-item]
    if data.get("namePrefix") is not None:
        out["name_prefix"] = data["namePrefix"]
    if data.get("names") is not None:
        import capo_cloudwatchomni.types.slo_name_filter_list

        out["names"] = capo_cloudwatchomni.types.slo_name_filter_list.deserialize_cbor(
            data["names"]
        )
    if data.get("ids") is not None:
        import capo_cloudwatchomni.types.slo_id_filter_list

        out["ids"] = capo_cloudwatchomni.types.slo_id_filter_list.deserialize_cbor(
            data["ids"]
        )
    if data.get("stateValue") is not None:
        import capo_cloudwatchomni.types.slo_state_list

        out["state_value"] = capo_cloudwatchomni.types.slo_state_list.deserialize_cbor(
            data["stateValue"]
        )
    return out

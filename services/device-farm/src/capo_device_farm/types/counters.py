"""Generated from Smithy shape ``com.amazonaws.devicefarm#Counters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.integer


class Counters(TypedDict, closed=True):
    total: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The total number of entities.</p>"""
    passed: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of passed entities.</p>"""
    failed: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of failed entities.</p>"""
    warned: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of warned entities.</p>"""
    errored: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of errored entities.</p>"""
    stopped: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of stopped entities.</p>"""
    skipped: NotRequired["capo_device_farm.types.integer.Integer"]
    """<p>The number of skipped entities.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Counters:
    out: Counters = {}  # type: ignore[typeddict-item]
    if data.get("total") is not None:
        out["total"] = data["total"]
    if data.get("passed") is not None:
        out["passed"] = data["passed"]
    if data.get("failed") is not None:
        out["failed"] = data["failed"]
    if data.get("warned") is not None:
        out["warned"] = data["warned"]
    if data.get("errored") is not None:
        out["errored"] = data["errored"]
    if data.get("stopped") is not None:
        out["stopped"] = data["stopped"]
    if data.get("skipped") is not None:
        out["skipped"] = data["skipped"]
    return out

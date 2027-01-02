"""Generated from Smithy shape ``com.amazonaws.drs#AssociateSourceNetworkStackResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.job


class AssociateSourceNetworkStackResponse(TypedDict, closed=True):
    job: NotRequired["capo_drs.types.job.Job"]
    """<p>The Source Network association Job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssociateSourceNetworkStackResponse:
    out: AssociateSourceNetworkStackResponse = {}  # type: ignore[typeddict-item]
    if data.get("job") is not None:
        import capo_drs.types.job

        out["job"] = capo_drs.types.job._deserialize_json(data["job"])
    return out


def _redact_sensitive(value: AssociateSourceNetworkStackResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "job" in value:
        import capo_drs.types.job

        out["job"] = capo_drs.types.job._redact_sensitive(value["job"])
    return out

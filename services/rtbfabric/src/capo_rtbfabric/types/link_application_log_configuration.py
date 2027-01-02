"""Generated from Smithy shape ``com.amazonaws.rtbfabric#LinkApplicationLogConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_rtbfabric.errors import DeserializationError

if TYPE_CHECKING:
    import capo_rtbfabric.types.link_application_log_sampling


class LinkApplicationLogConfiguration(TypedDict, closed=True):
    sampling: (
        "capo_rtbfabric.types.link_application_log_sampling.LinkApplicationLogSampling"
    )
    """<p>Describes a link application log sample.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LinkApplicationLogConfiguration) -> dict:
    out: dict = {}
    import capo_rtbfabric.types.link_application_log_sampling

    out["sampling"] = (
        capo_rtbfabric.types.link_application_log_sampling._serialize_json(
            value["sampling"]
        )
    )
    return out


def _deserialize_json(data: dict) -> LinkApplicationLogConfiguration:
    out: LinkApplicationLogConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("sampling") is not None:
        import capo_rtbfabric.types.link_application_log_sampling

        out["sampling"] = (
            capo_rtbfabric.types.link_application_log_sampling._deserialize_json(
                data["sampling"]
            )
        )
    else:
        raise DeserializationError("LinkApplicationLogConfiguration.sampling required")
    return out

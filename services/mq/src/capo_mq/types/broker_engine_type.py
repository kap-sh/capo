"""Generated from Smithy shape ``com.amazonaws.mq#BrokerEngineType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__list_of_engine_version
    import capo_mq.types.engine_type


class BrokerEngineType(TypedDict, closed=True):
    engine_type: NotRequired["capo_mq.types.engine_type.EngineType"]
    """<p>The broker's engine type.</p>"""
    engine_versions: NotRequired[
        "capo_mq.types.__list_of_engine_version.__listOfEngineVersion"
    ]
    """<p>The list of engine versions.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BrokerEngineType:
    out: BrokerEngineType = {}  # type: ignore[typeddict-item]
    if data.get("engineType") is not None:
        import capo_mq.types.engine_type

        out["engine_type"] = capo_mq.types.engine_type._deserialize_json(
            data["engineType"]
        )
    if data.get("engineVersions") is not None:
        import capo_mq.types.__list_of_engine_version

        out["engine_versions"] = (
            capo_mq.types.__list_of_engine_version._deserialize_json(
                data["engineVersions"]
            )
        )
    return out

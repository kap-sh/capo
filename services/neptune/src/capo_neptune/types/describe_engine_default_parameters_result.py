"""Generated from Smithy shape ``com.amazonaws.neptune#DescribeEngineDefaultParametersResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.engine_defaults


class DescribeEngineDefaultParametersResult(TypedDict, closed=True):
    engine_defaults: NotRequired["capo_neptune.types.engine_defaults.EngineDefaults"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeEngineDefaultParametersResult:
    out: DescribeEngineDefaultParametersResult = {}  # type: ignore[typeddict-item]
    child_engine_defaults = el.find("EngineDefaults")
    if child_engine_defaults is not None:
        import capo_neptune.types.engine_defaults

        out["engine_defaults"] = capo_neptune.types.engine_defaults._deserialize_query(
            child_engine_defaults
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.mediatailor#DashNodeProcessorConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediatailor.types.__map_of__string
    import capo_mediatailor.types.__string
    import capo_mediatailor.types.dash_node_filter_list
    import capo_mediatailor.types.runtime_type


class DashNodeProcessorConfiguration(TypedDict, closed=True):
    runtime: "capo_mediatailor.types.runtime_type.RuntimeType"
    """<p>The expression language used to evaluate expressions in the function configuration. The only supported value is <code>JSONATA</code>.</p>"""
    output: NotRequired["capo_mediatailor.types.__map_of__string.__mapOf__string"]
    """<p>A map of output bindings that MediaTailor evaluates for each DASH node that matches <code>NodeFilter</code> and, when specified, passes <code>RunCondition</code>. The required <code>node</code> binding must return exactly one node action: <code>$updateNode</code>, <code>$removeNode</code>, or <code>$passthroughNode</code>. Optional <code>player_params.&lt;name&gt;</code> bindings write strings, numbers, or booleans that persist for the player session. Optional <code>temp.&lt;name&gt;</code> bindings hold any JSON value for the current invocation and are not persisted. For more information about expression syntax, see <a href="https://docs.aws.amazon.com/mediatailor/latest/ug/monetization-functions-jsonata.html">JSONata expression reference</a> in the <i>MediaTailor User Guide</i>.</p>"""
    node_filter: "capo_mediatailor.types.dash_node_filter_list.DashNodeFilterList"
    """<p>A list of DASH node types used as the node filter for function evaluation. Currently supported values:</p> <ul> <li> <p> <code>EVENT_SCTE_35_BINARY</code> matches Event nodes in an EventStream whose <code>schemeIdUri</code> is <code>urn:scte:scte35:2014:xml+bin</code>.</p> </li> <li> <p> <code>EVENT_SCTE_35_SPLICE_INFO</code> matches Event nodes in an EventStream whose <code>schemeIdUri</code> is <code>urn:scte:scte35:2013:xml</code>.</p> </li> </ul>"""
    run_condition: NotRequired["capo_mediatailor.types.__string.__string"]
    """JSONata expression that must evaluate to true for the processor to run."""


# --- restJson1 ser/de ---
def _serialize_json(value: DashNodeProcessorConfiguration) -> dict:
    out: dict = {}
    import capo_mediatailor.types.runtime_type

    out["Runtime"] = capo_mediatailor.types.runtime_type._serialize_json(
        value["runtime"]
    )
    if "output" in value:
        import capo_mediatailor.types.__map_of__string

        out["Output"] = capo_mediatailor.types.__map_of__string._serialize_json(
            value["output"]
        )
    import capo_mediatailor.types.dash_node_filter_list

    out["NodeFilter"] = capo_mediatailor.types.dash_node_filter_list._serialize_json(
        value["node_filter"]
    )
    if "run_condition" in value:
        out["RunCondition"] = value["run_condition"]
    return out


def _deserialize_json(data: dict) -> DashNodeProcessorConfiguration:
    out: DashNodeProcessorConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Runtime") is not None:
        import capo_mediatailor.types.runtime_type

        out["runtime"] = capo_mediatailor.types.runtime_type._deserialize_json(
            data["Runtime"]
        )
    else:
        import typing

        out["runtime"] = typing.cast(
            "capo_mediatailor.types.runtime_type.RuntimeType", ""
        )
    if data.get("Output") is not None:
        import capo_mediatailor.types.__map_of__string

        out["output"] = capo_mediatailor.types.__map_of__string._deserialize_json(
            data["Output"]
        )
    if data.get("NodeFilter") is not None:
        import capo_mediatailor.types.dash_node_filter_list

        out["node_filter"] = (
            capo_mediatailor.types.dash_node_filter_list._deserialize_json(
                data["NodeFilter"]
            )
        )
    else:
        out["node_filter"] = []
    if data.get("RunCondition") is not None:
        out["run_condition"] = data["RunCondition"]
    return out

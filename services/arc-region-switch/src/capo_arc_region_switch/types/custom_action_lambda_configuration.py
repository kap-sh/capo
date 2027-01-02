"""Generated from Smithy shape ``com.amazonaws.arcregionswitch#CustomActionLambdaConfiguration``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_arc_region_switch.types.lambda_list
    import capo_arc_region_switch.types.lambda_ungraceful
    import capo_arc_region_switch.types.region_to_run_in


class CustomActionLambdaConfiguration(TypedDict, closed=True):
    timeout_minutes: "int"
    """<p>The timeout value specified for the configuration.</p>"""
    lambdas: "capo_arc_region_switch.types.lambda_list.LambdaList"
    """<p>The Amazon Web Services Lambda functions for the execution block.</p>"""
    retry_interval_minutes: "float"
    """<p>The retry interval specified.</p>"""
    region_to_run: "capo_arc_region_switch.types.region_to_run_in.RegionToRunIn"
    """<p>The Amazon Web Services Region for the function to run in. For recovery workflows use <code>activatingRegion</code> or <code>deactivatingRegion</code>. For post-recovery workflows, use <code>activeRegion</code> (the Region with customer traffic) or <code>inactiveRegion</code> (the Region with no customer traffic).</p>"""
    ungraceful: NotRequired[
        "capo_arc_region_switch.types.lambda_ungraceful.LambdaUngraceful"
    ]
    """<p>The settings for ungraceful execution.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CustomActionLambdaConfiguration) -> dict:
    out: dict = {}
    out["timeoutMinutes"] = value.get("timeout_minutes", 60)
    import capo_arc_region_switch.types.lambda_list

    out["lambdas"] = capo_arc_region_switch.types.lambda_list._serialize_aws_json_1_0(
        value["lambdas"]
    )
    out["retryIntervalMinutes"] = (
        "NaN"
        if value["retry_interval_minutes"] != value["retry_interval_minutes"]
        else "Infinity"
        if value["retry_interval_minutes"] == float("inf")
        else "-Infinity"
        if value["retry_interval_minutes"] == float("-inf")
        else value["retry_interval_minutes"]
    )
    import capo_arc_region_switch.types.region_to_run_in

    out["regionToRun"] = (
        capo_arc_region_switch.types.region_to_run_in._serialize_aws_json_1_0(
            value["region_to_run"]
        )
    )
    if "ungraceful" in value:
        import capo_arc_region_switch.types.lambda_ungraceful

        out["ungraceful"] = (
            capo_arc_region_switch.types.lambda_ungraceful._serialize_aws_json_1_0(
                value["ungraceful"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> CustomActionLambdaConfiguration:
    out: CustomActionLambdaConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("timeoutMinutes") is not None:
        out["timeout_minutes"] = data["timeoutMinutes"]
    else:
        out["timeout_minutes"] = 60
    if data.get("lambdas") is not None:
        import capo_arc_region_switch.types.lambda_list

        out["lambdas"] = (
            capo_arc_region_switch.types.lambda_list._deserialize_aws_json_1_0(
                data["lambdas"]
            )
        )
    else:
        out["lambdas"] = []
    if data.get("retryIntervalMinutes") is not None:
        out["retry_interval_minutes"] = float(data["retryIntervalMinutes"])
    else:
        out["retry_interval_minutes"] = 0.0
    if data.get("regionToRun") is not None:
        import capo_arc_region_switch.types.region_to_run_in

        out["region_to_run"] = (
            capo_arc_region_switch.types.region_to_run_in._deserialize_aws_json_1_0(
                data["regionToRun"]
            )
        )
    else:
        import typing

        out["region_to_run"] = typing.cast(
            "capo_arc_region_switch.types.region_to_run_in.RegionToRunIn", ""
        )
    if data.get("ungraceful") is not None:
        import capo_arc_region_switch.types.lambda_ungraceful

        out["ungraceful"] = (
            capo_arc_region_switch.types.lambda_ungraceful._deserialize_aws_json_1_0(
                data["ungraceful"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CustomActionLambdaConfiguration) -> dict:
    out: dict = {}
    out["timeoutMinutes"] = value.get("timeout_minutes", 60)
    import capo_arc_region_switch.types.lambda_list

    out["lambdas"] = capo_arc_region_switch.types.lambda_list._serialize_cbor(
        value["lambdas"]
    )
    out["retryIntervalMinutes"] = value["retry_interval_minutes"]
    import capo_arc_region_switch.types.region_to_run_in

    out["regionToRun"] = capo_arc_region_switch.types.region_to_run_in._serialize_cbor(
        value["region_to_run"]
    )
    if "ungraceful" in value:
        import capo_arc_region_switch.types.lambda_ungraceful

        out["ungraceful"] = (
            capo_arc_region_switch.types.lambda_ungraceful._serialize_cbor(
                value["ungraceful"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> CustomActionLambdaConfiguration:
    out: CustomActionLambdaConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("timeoutMinutes") is not None:
        out["timeout_minutes"] = data["timeoutMinutes"]
    else:
        out["timeout_minutes"] = 60
    if data.get("lambdas") is not None:
        import capo_arc_region_switch.types.lambda_list

        out["lambdas"] = capo_arc_region_switch.types.lambda_list._deserialize_cbor(
            data["lambdas"]
        )
    else:
        out["lambdas"] = []
    if data.get("retryIntervalMinutes") is not None:
        out["retry_interval_minutes"] = float(data["retryIntervalMinutes"])
    else:
        out["retry_interval_minutes"] = 0.0
    if data.get("regionToRun") is not None:
        import capo_arc_region_switch.types.region_to_run_in

        out["region_to_run"] = (
            capo_arc_region_switch.types.region_to_run_in._deserialize_cbor(
                data["regionToRun"]
            )
        )
    else:
        import typing

        out["region_to_run"] = typing.cast(
            "capo_arc_region_switch.types.region_to_run_in.RegionToRunIn", ""
        )
    if data.get("ungraceful") is not None:
        import capo_arc_region_switch.types.lambda_ungraceful

        out["ungraceful"] = (
            capo_arc_region_switch.types.lambda_ungraceful._deserialize_cbor(
                data["ungraceful"]
            )
        )
    return out


def _redact_sensitive(value: CustomActionLambdaConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "lambdas" in value:
        import capo_arc_region_switch.types.lambda_list

        out["lambdas"] = capo_arc_region_switch.types.lambda_list._redact_sensitive(
            value["lambdas"]
        )
    return out

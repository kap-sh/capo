"""Generated from Smithy shape ``com.amazonaws.applicationsignals#InstrumentationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_application_signals.types.capture_configuration
    import capo_application_signals.types.dynamic_instrumentation_attribute_filters
    import capo_application_signals.types.dynamic_instrumentation_signal_type
    import capo_application_signals.types.instrumentation_configuration_arn
    import capo_application_signals.types.instrumentation_type
    import capo_application_signals.types.location


class InstrumentationConfiguration(TypedDict, closed=True):
    instrumentation_type: (
        "capo_application_signals.types.instrumentation_type.InstrumentationType"
    )
    """<p>The type of instrumentation for this configuration.</p>"""
    service: "str"
    """<p>The service that this instrumentation configuration targets.</p>"""
    environment: "str"
    """<p>The environment where the service is running.</p>"""
    signal_type: "capo_application_signals.types.dynamic_instrumentation_signal_type.DynamicInstrumentationSignalType"
    """<p>The telemetry signal type for this instrumentation configuration.</p>"""
    location: "capo_application_signals.types.location.Location"
    """<p>The location where this instrumentation is applied.</p>"""
    location_hash: "str"
    """<p>The stable hash derived from the location that uniquely identifies this instrumentation point within the service and environment.</p>"""
    description: NotRequired["str"]
    """<p>An optional short description of the instrumentation configuration.</p>"""
    expires_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when this configuration expires.</p>"""
    attribute_filters: NotRequired[
        "capo_application_signals.types.dynamic_instrumentation_attribute_filters.DynamicInstrumentationAttributeFilters"
    ]
    """<p>Client-side filters that determine which instances apply this instrumentation.</p>"""
    capture_configuration: (
        "capo_application_signals.types.capture_configuration.CaptureConfiguration"
    )
    """<p>The capture settings for this instrumentation configuration.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp when this instrumentation configuration was created.</p>"""
    arn: "capo_application_signals.types.instrumentation_configuration_arn.InstrumentationConfigurationArn"
    """ARN for the instrumentation configuration"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstrumentationConfiguration:
    out: InstrumentationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("InstrumentationType") is not None:
        import capo_application_signals.types.instrumentation_type

        out["instrumentation_type"] = (
            capo_application_signals.types.instrumentation_type._deserialize_json(
                data["InstrumentationType"]
            )
        )
    else:
        import typing

        out["instrumentation_type"] = typing.cast(
            "capo_application_signals.types.instrumentation_type.InstrumentationType",
            "",
        )
    if data.get("Service") is not None:
        out["service"] = data["Service"]
    else:
        out["service"] = ""
    if data.get("Environment") is not None:
        out["environment"] = data["Environment"]
    else:
        out["environment"] = ""
    if data.get("SignalType") is not None:
        import capo_application_signals.types.dynamic_instrumentation_signal_type

        out["signal_type"] = (
            capo_application_signals.types.dynamic_instrumentation_signal_type._deserialize_json(
                data["SignalType"]
            )
        )
    else:
        import typing

        out["signal_type"] = typing.cast(
            "capo_application_signals.types.dynamic_instrumentation_signal_type.DynamicInstrumentationSignalType",
            "",
        )
    if data.get("Location") is not None:
        import capo_application_signals.types.location

        out["location"] = capo_application_signals.types.location._deserialize_json(
            data["Location"]
        )
    else:
        out["location"] = {"$unknown": {"name": ""}}
    if data.get("LocationHash") is not None:
        out["location_hash"] = data["LocationHash"]
    else:
        out["location_hash"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("ExpiresAt") is not None:
        import capo_application_signals.types._prelude.timestamp

        out["expires_at"] = (
            capo_application_signals.types._prelude.timestamp._deserialize_json(
                data["ExpiresAt"]
            )
        )
    if data.get("AttributeFilters") is not None:
        import capo_application_signals.types.dynamic_instrumentation_attribute_filters

        out["attribute_filters"] = (
            capo_application_signals.types.dynamic_instrumentation_attribute_filters._deserialize_json(
                data["AttributeFilters"]
            )
        )
    if data.get("CaptureConfiguration") is not None:
        import capo_application_signals.types.capture_configuration

        out["capture_configuration"] = (
            capo_application_signals.types.capture_configuration._deserialize_json(
                data["CaptureConfiguration"]
            )
        )
    else:
        out["capture_configuration"] = {"$unknown": {"name": ""}}
    if data.get("CreatedAt") is not None:
        import capo_application_signals.types._prelude.timestamp

        out["created_at"] = (
            capo_application_signals.types._prelude.timestamp._deserialize_json(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("ARN") is not None:
        out["arn"] = data["ARN"]
    else:
        out["arn"] = ""
    return out

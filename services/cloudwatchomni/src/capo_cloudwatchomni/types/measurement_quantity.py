"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#MeasurementQuantity``."""

from typing import TypeAlias

"""What was measured: "logEventCount", "errorRate", "requestRate" or "latency". Open-ended — new quantities are added without a model change, so treat an unrecognized value as opaque rather than failing. A CloudWatch metric name is reserved for a future signal type; no signal type emits one today."""
MeasurementQuantity: TypeAlias = str

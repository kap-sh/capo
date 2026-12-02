"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#MeasurementStatistic``."""

from typing import TypeAlias

"""How the quantity was aggregated, in CloudWatch's sense: "Sum", "Average", "Maximum", "Minimum", "SampleCount", or a percentile such as "p99". Open-ended — new statistics are added without a model change, so treat an unrecognized value as opaque rather than failing."""
MeasurementStatistic: TypeAlias = str

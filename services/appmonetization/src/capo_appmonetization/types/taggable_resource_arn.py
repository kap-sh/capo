"""Generated from Smithy shape ``com.amazonaws.appmonetization#TaggableResourceArn``."""

from typing import TypeAlias

"""ARN of a taggable resource: an app (`arn:{partition}:appmonetization:{region}:{account}:apps/{appId}`), a pricing plan (`.../apps/{appId}/plans/{planId}`), a billing metric (`.../apps/{appId}/metrics/{metricId}`) or a one-time price (`.../apps/{appId}/one-time-price/{oneTimePriceId}`). The id segments follow the AppId, PlanId, MetricId and OneTimePriceId grammars."""
TaggableResourceArn: TypeAlias = str

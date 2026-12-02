"""Generated from Smithy shape ``com.amazonaws.sagemaker#GlobalInferenceGatewayRoutingWeight``."""

from typing import TypeAlias

"""The relative weight of one routing signal, from 0 to 1. A weight of 0 turns the signal off. When you specify `Weights`, specify all four weights. The weights must sum to 1.0, within 0.001."""
GlobalInferenceGatewayRoutingWeight: TypeAlias = float

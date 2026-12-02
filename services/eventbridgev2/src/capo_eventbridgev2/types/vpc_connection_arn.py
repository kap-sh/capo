"""Generated from Smithy shape ``com.amazonaws.eventbridgev2#VpcConnectionArn``."""

from typing import TypeAlias

"""<p>ARN of a VPC connection EventBridge creates to an Amazon MSK cluster. EventBridge owns the connection, so the account in the ARN is an EventBridge account, not the caller's.</p>"""
VpcConnectionArn: TypeAlias = str

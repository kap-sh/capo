"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#ExecutionRoleArn``."""

from typing import TypeAlias

"""The ARN of an IAM role in the caller's account that the service assumes to perform the experiment's hosted runs and write run records. Every DATASET experiment requires one, regardless of the credentials the caller signs requests with. The role's trust policy must allow the CloudWatch service principal to assume it, with conditions on the experiment's account (aws:SourceAccount) and ARN (aws:SourceArn)."""
ExecutionRoleArn: TypeAlias = str

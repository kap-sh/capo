"""Generated from Smithy shape ``com.amazonaws.acm#InventoryNotificationTopicArn``."""

from typing import TypeAlias

"""An Amazon SNS topic ARN, such as arn:aws:sns:us-east-1:111122223333:cert-expiry. The ARN of a FIFO topic (a name ending in .fifo) matches the pattern. It can be stored while Enabled is false, but it is rejected with Enabled true."""
InventoryNotificationTopicArn: TypeAlias = str

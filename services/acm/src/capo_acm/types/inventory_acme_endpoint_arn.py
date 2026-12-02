"""Generated from Smithy shape ``com.amazonaws.acm#InventoryAcmeEndpointArn``."""

from typing import TypeAlias

"""The ARN of the ACME endpoint an ACME certificate was issued through, as ACM reports it in DescribeCertificate, in the form `arn:<partition>:acm:<region>:<account-id>:acme-endpoint/<endpoint-id>`."""
InventoryAcmeEndpointArn: TypeAlias = str

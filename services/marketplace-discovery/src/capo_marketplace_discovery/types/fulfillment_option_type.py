"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#FulfillmentOptionType``."""

from typing import Literal, TypeAlias, cast

"""<p>The type of a fulfillment option, which is how you deploy or access the product. This field has one of the following values:</p> <dl> <dt>AMAZON_MACHINE_IMAGE</dt> <dd> <p>An Amazon Machine Image (AMI) that you launch on Amazon EC2.</p> </dd> <dt>API</dt> <dd> <p>An API that you call, such as an agent, a guardrail, a knowledge base, or a Model Context Protocol (MCP) server.</p> </dd> <dt>AWS_VPC_SSE_CONNECT</dt> <dd> <p>An AWS VPC SSE Connect fulfillment option.</p> </dd> <dt>CLOUDFORMATION_TEMPLATE</dt> <dd> <p>An AWS CloudFormation template that you deploy.</p> </dd> <dt>CONTAINER</dt> <dd> <p>A container image.</p> </dd> <dt>DATA_AS_A_SERVICE</dt> <dd> <p>A Data as a Service fulfillment option.</p> </dd> <dt>DATA_EXCHANGE</dt> <dd> <p>A data set that you access through AWS Data Exchange.</p> </dd> <dt>EC2_IMAGE_BUILDER_COMPONENT</dt> <dd> <p>An EC2 Image Builder component.</p> </dd> <dt>ECR_PUBLIC</dt> <dd> <p>An Amazon Elastic Container Registry (Amazon ECR) Public fulfillment option.</p> </dd> <dt>EKS_ADD_ON</dt> <dd> <p>An Amazon EKS add-on.</p> </dd> <dt>HELM</dt> <dd> <p>A Helm chart.</p> </dd> <dt>PROFESSIONAL_SERVICES</dt> <dd> <p>A professional service that the seller delivers to you.</p> </dd> <dt>RTB_MODULE</dt> <dd> <p>An AWS RTB Fabric Module fulfillment option.</p> </dd> <dt>SAAS</dt> <dd> <p>A Software as a Service (SaaS) product that you access through the seller's website.</p> </dd> <dt>SAGEMAKER_ALGORITHM</dt> <dd> <p>An Amazon SageMaker algorithm.</p> </dd> <dt>SAGEMAKER_MODEL</dt> <dd> <p>An Amazon SageMaker model.</p> </dd> </dl>"""
FulfillmentOptionType: TypeAlias = Literal[
    "AMAZON_MACHINE_IMAGE",
    "API",
    "CLOUDFORMATION_TEMPLATE",
    "CONTAINER",
    "HELM",
    "EKS_ADD_ON",
    "EC2_IMAGE_BUILDER_COMPONENT",
    "DATA_EXCHANGE",
    "PROFESSIONAL_SERVICES",
    "SAAS",
    "SAGEMAKER_ALGORITHM",
    "SAGEMAKER_MODEL",
    "RTB_MODULE",
    "ECR_PUBLIC",
    "DATA_AS_A_SERVICE",
    "AWS_VPC_SSE_CONNECT",
]


# --- restJson1 ser/de ---
def serialize_json(value: FulfillmentOptionType) -> str:
    return value


def deserialize_json(data: str) -> FulfillmentOptionType:
    return cast(FulfillmentOptionType, data)

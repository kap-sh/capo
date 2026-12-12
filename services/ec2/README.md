# capo-ec2: typed, async Python SDK for Amazon EC2

`capo-ec2` is a typed Python SDK for Amazon EC2. `AsyncEC2Client` works with asyncio and trio, and `EC2Client` has the same methods for sync code. Requests and responses are typed with TypedDicts, so your editor and type checker know every field.

Amazon VPC has no package of its own: its API is part of EC2, so this package also manages VPCs, subnets, security groups, route tables and the rest of EC2 networking.

It is part of [capo](https://capo-sdk.dev/), a community-driven alternative to boto3 and aioboto3, built on its own HTTP stack instead of botocore and generated from the official AWS Smithy models. Documentation: [https://capo-sdk.dev/services/ec2/](https://capo-sdk.dev/services/ec2/)

## Install capo-ec2

```
pip install capo-ec2
```

## List EC2 instances in Python

```python
from capo_ec2 import AsyncEC2Client


async def main():
    async with AsyncEC2Client(region="us-east-1") as ec2:
        # Instances come grouped in reservations, one per launch request: the
        # paginator yields the reservations of every page
        async for reservation in ec2.iter_describe_instances():
            for instance in reservation.get("instances", []):
                tags = {tag.get("key"): tag.get("value") for tag in instance.get("tags", [])}
                state = instance.get("state", {}).get("name")
                print(instance.get("instance_id"), state, tags.get("Name"))

        # Only running instances. A filter is a name and the values it accepts
        async for reservation in ec2.iter_describe_instances(
            filters=[{"name": "instance-state-name", "values": ["running"]}],
        ):
            for instance in reservation.get("instances", []):
                print(instance.get("instance_id"), instance.get("public_ip_address"))

        # By tag: "tag:<key>" matches the tag's value. An instance has to match
        # every filter, and any one value of each
        async for reservation in ec2.iter_describe_instances(
            filters=[
                {"name": "tag:env", "values": ["prod"]},
                {"name": "instance-state-name", "values": ["running", "stopped"]},
            ],
        ):
            for instance in reservation.get("instances", []):
                print(instance.get("instance_id"), instance.get("private_ip_address"))
```

```python
from capo_ec2 import EC2Client


def main():
    with EC2Client(region="us-east-1") as ec2:
        # The sync client: the same methods, without async and await
        for reservation in ec2.iter_describe_instances(
            filters=[{"name": "instance-state-name", "values": ["running"]}],
        ):
            for instance in reservation.get("instances", []):
                print(instance.get("instance_id"), instance.get("instance_type"))
```

## Launch an EC2 instance and wait until it is running

```python
import base64

from capo_ec2 import AsyncEC2Client


async def main():
    async with AsyncEC2Client(region="us-east-1") as ec2:
        # One t3.micro, named through its Name tag. EC2 launches up to max_count
        # instances, and none if it cannot launch min_count. User data is sent as
        # is: base64-encode it yourself
        reservation = await ec2.run_instances(
            image_id="ami-0123456789abcdef0",
            instance_type="t3.micro",
            min_count=1,
            max_count=1,
            security_group_ids=["sg-0123456789abcdef0"],
            user_data=base64.b64encode(b"#!/bin/bash\ndnf install -y nginx").decode(),
            tag_specifications=[
                {"resource_type": "instance", "tags": [{"key": "Name", "value": "web-1"}]},
            ],
        )
        instances = reservation.get("instances", [])
        ids = [instance["instance_id"] for instance in instances if "instance_id" in instance]

        # The instance starts out pending. Poll for up to five minutes until it
        # runs; the waiter returns the last describe_instances response
        response = await ec2.wait_until_instance_running(instance_ids=ids, max_wait_time=300)
        for reservation in response.get("reservations", []):
            for instance in reservation.get("instances", []):
                print(instance.get("instance_id"), instance.get("public_ip_address"))
```

## Stop, start and terminate EC2 instances

```python
from capo_ec2 import AsyncEC2Client


async def main():
    async with AsyncEC2Client(region="us-east-1") as ec2:
        ids = ["i-0123456789abcdef0"]

        # Stop: compute is no longer billed, but the instance keeps its EBS volumes
        response = await ec2.stop_instances(instance_ids=ids)
        for change in response.get("stopping_instances", []):
            print(change.get("instance_id"), change.get("current_state", {}).get("name"))
        await ec2.wait_until_instance_stopped(instance_ids=ids, max_wait_time=600)

        # Start it again
        await ec2.start_instances(instance_ids=ids)
        await ec2.wait_until_instance_running(instance_ids=ids, max_wait_time=300)

        # Terminate: the instance is gone for good, and so are the volumes
        # set to be deleted on termination, as root volumes are by default
        await ec2.terminate_instances(instance_ids=ids)
        await ec2.wait_until_instance_terminated(instance_ids=ids, max_wait_time=600)
```

## Tag EC2 instances and other resources

```python
from capo_ec2 import AsyncEC2Client


async def main():
    async with AsyncEC2Client(region="us-east-1") as ec2:
        # Add tags, or overwrite their values, on any EC2 resources at once:
        # instances, volumes, AMIs, security groups, VPCs and so on
        await ec2.create_tags(
            resources=["i-0123456789abcdef0", "vol-0123456789abcdef0"],
            tags=[{"key": "env", "value": "prod"}, {"key": "team", "value": "web"}],
        )

        # Remove a tag. Given with a value, it is removed only if it has that value
        await ec2.delete_tags(resources=["i-0123456789abcdef0"], tags=[{"key": "team"}])
```

## Find the latest Amazon Linux AMI

```python
from capo_ec2 import AsyncEC2Client


async def main():
    async with AsyncEC2Client(region="us-east-1") as ec2:
        # Amazon Linux 2023 images for x86_64, published by Amazon itself
        images = [
            image
            async for image in ec2.iter_describe_images(
                owners=["amazon"],
                filters=[
                    {"name": "name", "values": ["al2023-ami-2023.*-x86_64"]},
                    {"name": "state", "values": ["available"]},
                ],
            )
        ]

        # creation_date is an ISO 8601 string, so the newest image sorts last
        latest = max(images, key=lambda image: image.get("creation_date", ""))
        print(latest.get("image_id"), latest.get("name"))
```

AWS also publishes the ID of the latest Amazon Linux image as the public SSM parameter `/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64`, which `get_parameter` of [capo-ssm](https://pypi.org/project/capo-ssm/) reads in one call.

## Create a security group and open a port

```python
from capo_ec2 import AsyncEC2Client


async def main():
    async with AsyncEC2Client(region="us-east-1") as ec2:
        # A security group belongs to a VPC; without vpc_id it is created in the
        # region's default VPC
        response = await ec2.create_security_group(
            group_name="web",
            description="Web servers",
            vpc_id="vpc-0123456789abcdef0",
        )
        group_id = response.get("group_id")

        # Let in HTTPS from anywhere and SSH from one network. A rule is a
        # protocol, a port range and where the traffic may come from
        await ec2.authorize_security_group_ingress(
            group_id=group_id,
            ip_permissions=[
                {
                    "ip_protocol": "tcp",
                    "from_port": 443,
                    "to_port": 443,
                    "ip_ranges": [{"cidr_ip": "0.0.0.0/0", "description": "HTTPS"}],
                },
                {
                    "ip_protocol": "tcp",
                    "from_port": 22,
                    "to_port": 22,
                    "ip_ranges": [{"cidr_ip": "203.0.113.0/24", "description": "Office SSH"}],
                },
            ],
        )
```

## List and create VPCs and subnets

```python
from capo_ec2 import AsyncEC2Client


async def main():
    async with AsyncEC2Client(region="us-east-1") as ec2:
        # The region's default VPC, and its subnets: one per Availability Zone
        async for vpc in ec2.iter_describe_vpcs(filters=[{"name": "is-default", "values": ["true"]}]):
            print(vpc.get("vpc_id"), vpc.get("cidr_block"))

        async for subnet in ec2.iter_describe_subnets(
            filters=[{"name": "default-for-az", "values": ["true"]}],
        ):
            print(subnet.get("subnet_id"), subnet.get("availability_zone"), subnet.get("cidr_block"))

        # A new VPC, and a subnet that takes part of its range in one Availability Zone
        response = await ec2.create_vpc(
            cidr_block="10.0.0.0/16",
            tag_specifications=[{"resource_type": "vpc", "tags": [{"key": "Name", "value": "app"}]}],
        )
        vpc_id = response.get("vpc", {}).get("vpc_id")

        response = await ec2.create_subnet(
            vpc_id=vpc_id,
            cidr_block="10.0.1.0/24",
            availability_zone="us-east-1a",
        )
        print(response.get("subnet", {}).get("subnet_id"))
```

## Check permissions with an EC2 dry run

```python
from capo_ec2 import AsyncEC2Client
from capo_ec2.errors import UnknownServiceError


async def main():
    async with AsyncEC2Client(region="us-east-1") as ec2:
        # With dry_run=True, EC2 checks the request and your permissions without
        # doing anything, and always answers with an error: DryRunOperation if the
        # call would have succeeded, UnauthorizedOperation if you may not make it
        try:
            await ec2.terminate_instances(instance_ids=["i-0123456789abcdef0"], dry_run=True)
        except UnknownServiceError as e:
            if e.code == "DryRunOperation":
                print("allowed")
            elif e.code == "UnauthorizedOperation":
                print("not allowed")
            else:
                raise
```

## Handle EC2 errors

```python
from capo_ec2 import AsyncEC2Client
from capo_ec2.errors import UnknownServiceError, WaiterFailedError, WaiterTimeoutError


async def main():
    async with AsyncEC2Client(region="us-east-1") as ec2:
        # EC2 describes none of its errors in its API model, so every error it
        # returns is an UnknownServiceError, told apart by its code
        try:
            await ec2.start_instances(instance_ids=["i-0123456789abcdef0"])
        except UnknownServiceError as e:
            if e.code == "InvalidInstanceID.NotFound":
                print("no such instance")
            else:
                print(e.code, e.message)

        # A waiter raises WaiterFailedError once the state waited for is out of
        # reach, such as an instance stopping or terminated while waiting for it
        # to run, and WaiterTimeoutError once max_wait_time seconds have passed
        try:
            await ec2.wait_until_instance_running(instance_ids=["i-0123456789abcdef0"], max_wait_time=300)
        except WaiterFailedError as e:
            print(e.reason)
        except WaiterTimeoutError:
            print("still not running")
```

## Configure EC2 retries

```python
from capo_ec2 import AsyncEC2Client


async def main():
    async with AsyncEC2Client(region="us-east-1", retry_max_attempts=5) as ec2:
        # Throttling (RequestLimitExceeded), server errors and network failures are
        # retried. Every call of this client gets five attempts instead of the
        # default three. run_instances sends one client_token for all attempts,
        # so a retry never launches a second instance
        await ec2.describe_instances(instance_ids=["i-0123456789abcdef0"])
```

```python
from capo_ec2 import AsyncEC2Client


async def main():
    async with AsyncEC2Client(region="us-east-1") as ec2:
        # No retries for this call
        await ec2.describe_instances(
            instance_ids=["i-0123456789abcdef0"],
            config_overrides={"retry_max_attempts": 1},
        )
```

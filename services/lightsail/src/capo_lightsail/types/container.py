"""Generated from Smithy shape ``com.amazonaws.lightsail#Container``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.environment
    import capo_lightsail.types.port_map
    import capo_lightsail.types.string
    import capo_lightsail.types.string_list


class Container(TypedDict, closed=True):
    image: NotRequired["capo_lightsail.types.string.string"]
    """<p>The name of the image used for the container.</p> <p>Container images sourced from your Lightsail container service, that are registered and stored on your service, start with a colon (<code>:</code>). For example, if your container service name is <code>container-service-1</code>, the container image label is <code>mystaticsite</code>, and you want to use the third (<code>3</code>) version of the registered container image, then you should specify <code>:container-service-1.mystaticsite.3</code>. To use the latest version of a container image, specify <code>latest</code> instead of a version number (for example, <code>:container-service-1.mystaticsite.latest</code>). Lightsail will automatically use the highest numbered version of the registered container image.</p> <p>Container images sourced from a public registry like Docker Hub don't start with a colon. For example, <code>nginx:latest</code> or <code>nginx</code>.</p> <important> <p>The container image must be built for the <code>linux/amd64</code> platform, because Amazon Lightsail container services run on the <code>x86_64</code> architecture. An image built for another platform fails to start, and the deployment fails.</p> </important>"""
    command: NotRequired["capo_lightsail.types.string_list.StringList"]
    """<p>The launch command for the container.</p>"""
    environment: NotRequired["capo_lightsail.types.environment.Environment"]
    """<p>The environment variables of the container.</p>"""
    ports: NotRequired["capo_lightsail.types.port_map.PortMap"]
    """<p>The open firewall ports of the container.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: Container) -> dict:
    out: dict = {}
    if "image" in value:
        out["image"] = value["image"]
    if "command" in value:
        import capo_lightsail.types.string_list

        out["command"] = capo_lightsail.types.string_list._serialize_aws_json_1_1(
            value["command"]
        )
    if "environment" in value:
        import capo_lightsail.types.environment

        out["environment"] = capo_lightsail.types.environment._serialize_aws_json_1_1(
            value["environment"]
        )
    if "ports" in value:
        import capo_lightsail.types.port_map

        out["ports"] = capo_lightsail.types.port_map._serialize_aws_json_1_1(
            value["ports"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> Container:
    out: Container = {}  # type: ignore[typeddict-item]
    if data.get("image") is not None:
        out["image"] = data["image"]
    if data.get("command") is not None:
        import capo_lightsail.types.string_list

        out["command"] = capo_lightsail.types.string_list._deserialize_aws_json_1_1(
            data["command"]
        )
    if data.get("environment") is not None:
        import capo_lightsail.types.environment

        out["environment"] = capo_lightsail.types.environment._deserialize_aws_json_1_1(
            data["environment"]
        )
    if data.get("ports") is not None:
        import capo_lightsail.types.port_map

        out["ports"] = capo_lightsail.types.port_map._deserialize_aws_json_1_1(
            data["ports"]
        )
    return out

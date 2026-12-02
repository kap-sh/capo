"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacityReservationResourceAssociation``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_sagemaker.errors import DeserializationError, SerializationError
from capo_sagemaker.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_sagemaker.types.capacity_reservation_endpoints_association
    import capo_sagemaker.types.capacity_reservation_hyper_pod_clusters_association


class CapacityReservationResourceAssociationHyperPodClustersMember(
    TypedDict, closed=True
):
    HyperPodClusters: "capo_sagemaker.types.capacity_reservation_hyper_pod_clusters_association.CapacityReservationHyperPodClustersAssociation"


class CapacityReservationResourceAssociationEndpointsMember(TypedDict, closed=True):
    Endpoints: "capo_sagemaker.types.capacity_reservation_endpoints_association.CapacityReservationEndpointsAssociation"


CapacityReservationResourceAssociation: TypeAlias = (
    CapacityReservationResourceAssociationHyperPodClustersMember
    | CapacityReservationResourceAssociationEndpointsMember
    | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: CapacityReservationResourceAssociation) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CapacityReservationResourceAssociation: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "HyperPodClusters" in value:
        import capo_sagemaker.types.capacity_reservation_hyper_pod_clusters_association

        return {
            "HyperPodClusters": capo_sagemaker.types.capacity_reservation_hyper_pod_clusters_association.serialize_aws_json_1_1(
                value["HyperPodClusters"]
            )
        }
    elif "Endpoints" in value:
        import capo_sagemaker.types.capacity_reservation_endpoints_association

        return {
            "Endpoints": capo_sagemaker.types.capacity_reservation_endpoints_association.serialize_aws_json_1_1(
                value["Endpoints"]
            )
        }
    else:
        raise SerializationError(
            "CapacityReservationResourceAssociation: no variant present"
        )


def deserialize_aws_json_1_1(data: dict) -> CapacityReservationResourceAssociation:
    if data.get("HyperPodClusters") is not None:
        import capo_sagemaker.types.capacity_reservation_hyper_pod_clusters_association

        return {
            "HyperPodClusters": capo_sagemaker.types.capacity_reservation_hyper_pod_clusters_association.deserialize_aws_json_1_1(
                data["HyperPodClusters"]
            )
        }
    elif data.get("Endpoints") is not None:
        import capo_sagemaker.types.capacity_reservation_endpoints_association

        return {
            "Endpoints": capo_sagemaker.types.capacity_reservation_endpoints_association.deserialize_aws_json_1_1(
                data["Endpoints"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "CapacityReservationResourceAssociation: no recognized variant key"
        )

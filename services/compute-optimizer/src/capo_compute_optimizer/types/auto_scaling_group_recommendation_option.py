"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#AutoScalingGroupRecommendationOption``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer.types.auto_scaling_group_configuration
    import capo_compute_optimizer.types.auto_scaling_group_savings_opportunity_after_discounts
    import capo_compute_optimizer.types.gpu_info
    import capo_compute_optimizer.types.migration_effort
    import capo_compute_optimizer.types.performance_risk
    import capo_compute_optimizer.types.projected_utilization_metrics
    import capo_compute_optimizer.types.rank
    import capo_compute_optimizer.types.savings_opportunity


class AutoScalingGroupRecommendationOption(TypedDict, closed=True):
    configuration: NotRequired[
        "capo_compute_optimizer.types.auto_scaling_group_configuration.AutoScalingGroupConfiguration"
    ]
    """<p>An array of objects that describe an Auto Scaling group configuration.</p>"""
    instance_gpu_info: NotRequired["capo_compute_optimizer.types.gpu_info.GpuInfo"]
    """<p> Describes the GPU accelerator settings for the recommended instance type of the Auto Scaling group. </p>"""
    projected_utilization_metrics: NotRequired[
        "capo_compute_optimizer.types.projected_utilization_metrics.ProjectedUtilizationMetrics"
    ]
    """<p>An array of objects that describe the projected utilization metrics of the Auto Scaling group recommendation option.</p> <note> <p>The <code>Cpu</code> and <code>Memory</code> metrics are the only projected utilization metrics returned. Additionally, the <code>Memory</code> metric is returned only for resources that have the unified CloudWatch agent installed on them. For more information, see <a href="https://docs.aws.amazon.com/compute-optimizer/latest/ug/metrics.html#cw-agent">Enabling Memory Utilization with the CloudWatch Agent</a>.</p> </note>"""
    performance_risk: "capo_compute_optimizer.types.performance_risk.PerformanceRisk"
    """<p>The performance risk of the Auto Scaling group configuration recommendation.</p> <p>Performance risk indicates the likelihood of the recommended instance type not meeting the resource needs of your workload. Compute Optimizer calculates an individual performance risk score for each specification of the recommended instance, including CPU, memory, EBS throughput, EBS IOPS, disk throughput, disk IOPS, network throughput, and network PPS. The performance risk of the recommended instance is calculated as the maximum performance risk score across the analyzed resource specifications.</p> <p>The value ranges from <code>0</code> - <code>4</code>, with <code>0</code> meaning that the recommended resource is predicted to always provide enough hardware capability. The higher the performance risk is, the more likely you should validate whether the recommendation will meet the performance requirements of your workload before migrating your resource.</p>"""
    rank: "capo_compute_optimizer.types.rank.Rank"
    """<p>The rank of the Auto Scaling group recommendation option.</p> <p>The top recommendation option is ranked as <code>1</code>.</p>"""
    savings_opportunity: NotRequired[
        "capo_compute_optimizer.types.savings_opportunity.SavingsOpportunity"
    ]
    """<p>An object that describes the savings opportunity for the Auto Scaling group recommendation option. Savings opportunity includes the estimated monthly savings amount and percentage.</p>"""
    savings_opportunity_after_discounts: NotRequired[
        "capo_compute_optimizer.types.auto_scaling_group_savings_opportunity_after_discounts.AutoScalingGroupSavingsOpportunityAfterDiscounts"
    ]
    """<p> An object that describes the savings opportunity for the Auto Scaling group recommendation option that includes Savings Plans and Reserved Instances discounts. Savings opportunity includes the estimated monthly savings and percentage. </p>"""
    migration_effort: NotRequired[
        "capo_compute_optimizer.types.migration_effort.MigrationEffort"
    ]
    """<p>The level of effort required to migrate from the current instance type to the recommended instance type.</p> <p>For example, the migration effort is <code>Low</code> if Amazon EMR is the inferred workload type and an Amazon Web Services Graviton instance type is recommended. The migration effort is <code>Medium</code> if a workload type couldn't be inferred but an Amazon Web Services Graviton instance type is recommended. The migration effort is <code>VeryLow</code> if both the current and recommended instance types are of the same CPU architecture.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AutoScalingGroupRecommendationOption:
    out: AutoScalingGroupRecommendationOption = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_compute_optimizer.types.auto_scaling_group_configuration

        out["configuration"] = (
            capo_compute_optimizer.types.auto_scaling_group_configuration._deserialize_aws_json_1_0(
                data["configuration"]
            )
        )
    if data.get("instanceGpuInfo") is not None:
        import capo_compute_optimizer.types.gpu_info

        out["instance_gpu_info"] = (
            capo_compute_optimizer.types.gpu_info._deserialize_aws_json_1_0(
                data["instanceGpuInfo"]
            )
        )
    if data.get("projectedUtilizationMetrics") is not None:
        import capo_compute_optimizer.types.projected_utilization_metrics

        out["projected_utilization_metrics"] = (
            capo_compute_optimizer.types.projected_utilization_metrics._deserialize_aws_json_1_0(
                data["projectedUtilizationMetrics"]
            )
        )
    if data.get("performanceRisk") is not None:
        out["performance_risk"] = float(data["performanceRisk"])
    else:
        out["performance_risk"] = 0
    if data.get("rank") is not None:
        out["rank"] = data["rank"]
    else:
        out["rank"] = 0
    if data.get("savingsOpportunity") is not None:
        import capo_compute_optimizer.types.savings_opportunity

        out["savings_opportunity"] = (
            capo_compute_optimizer.types.savings_opportunity._deserialize_aws_json_1_0(
                data["savingsOpportunity"]
            )
        )
    if data.get("savingsOpportunityAfterDiscounts") is not None:
        import capo_compute_optimizer.types.auto_scaling_group_savings_opportunity_after_discounts

        out["savings_opportunity_after_discounts"] = (
            capo_compute_optimizer.types.auto_scaling_group_savings_opportunity_after_discounts._deserialize_aws_json_1_0(
                data["savingsOpportunityAfterDiscounts"]
            )
        )
    if data.get("migrationEffort") is not None:
        import capo_compute_optimizer.types.migration_effort

        out["migration_effort"] = (
            capo_compute_optimizer.types.migration_effort._deserialize_aws_json_1_0(
                data["migrationEffort"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> AutoScalingGroupRecommendationOption:
    out: AutoScalingGroupRecommendationOption = {}  # type: ignore[typeddict-item]
    if data.get("configuration") is not None:
        import capo_compute_optimizer.types.auto_scaling_group_configuration

        out["configuration"] = (
            capo_compute_optimizer.types.auto_scaling_group_configuration._deserialize_cbor(
                data["configuration"]
            )
        )
    if data.get("instanceGpuInfo") is not None:
        import capo_compute_optimizer.types.gpu_info

        out["instance_gpu_info"] = (
            capo_compute_optimizer.types.gpu_info._deserialize_cbor(
                data["instanceGpuInfo"]
            )
        )
    if data.get("projectedUtilizationMetrics") is not None:
        import capo_compute_optimizer.types.projected_utilization_metrics

        out["projected_utilization_metrics"] = (
            capo_compute_optimizer.types.projected_utilization_metrics._deserialize_cbor(
                data["projectedUtilizationMetrics"]
            )
        )
    if data.get("performanceRisk") is not None:
        out["performance_risk"] = float(data["performanceRisk"])
    else:
        out["performance_risk"] = 0
    if data.get("rank") is not None:
        out["rank"] = data["rank"]
    else:
        out["rank"] = 0
    if data.get("savingsOpportunity") is not None:
        import capo_compute_optimizer.types.savings_opportunity

        out["savings_opportunity"] = (
            capo_compute_optimizer.types.savings_opportunity._deserialize_cbor(
                data["savingsOpportunity"]
            )
        )
    if data.get("savingsOpportunityAfterDiscounts") is not None:
        import capo_compute_optimizer.types.auto_scaling_group_savings_opportunity_after_discounts

        out["savings_opportunity_after_discounts"] = (
            capo_compute_optimizer.types.auto_scaling_group_savings_opportunity_after_discounts._deserialize_cbor(
                data["savingsOpportunityAfterDiscounts"]
            )
        )
    if data.get("migrationEffort") is not None:
        import capo_compute_optimizer.types.migration_effort

        out["migration_effort"] = (
            capo_compute_optimizer.types.migration_effort._deserialize_cbor(
                data["migrationEffort"]
            )
        )
    return out

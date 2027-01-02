from __future__ import annotations

import datetime
import uuid
from typing import TYPE_CHECKING, Any, Optional

from capo_cloudwatchomni._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.client_token
    import capo_cloudwatchomni.types.complete_experiment_run_input
    import capo_cloudwatchomni.types.complete_experiment_run_output
    import capo_cloudwatchomni.types.control_source
    import capo_cloudwatchomni.types.create_experiment_input
    import capo_cloudwatchomni.types.create_experiment_output
    import capo_cloudwatchomni.types.delete_experiment_input
    import capo_cloudwatchomni.types.delete_experiment_output
    import capo_cloudwatchomni.types.delete_experiment_run_input
    import capo_cloudwatchomni.types.delete_experiment_run_output
    import capo_cloudwatchomni.types.description
    import capo_cloudwatchomni.types.detail_text
    import capo_cloudwatchomni.types.experiment_case_result_list
    import capo_cloudwatchomni.types.experiment_config
    import capo_cloudwatchomni.types.experiment_evaluator_list
    import capo_cloudwatchomni.types.experiment_id
    import capo_cloudwatchomni.types.experiment_name
    import capo_cloudwatchomni.types.experiment_rule
    import capo_cloudwatchomni.types.experiment_run_dataset
    import capo_cloudwatchomni.types.experiment_run_id
    import capo_cloudwatchomni.types.experiment_run_id_or_empty
    import capo_cloudwatchomni.types.experiment_run_summary
    import capo_cloudwatchomni.types.experiment_summary
    import capo_cloudwatchomni.types.experiment_target
    import capo_cloudwatchomni.types.experiment_type
    import capo_cloudwatchomni.types.get_experiment_input
    import capo_cloudwatchomni.types.get_experiment_output
    import capo_cloudwatchomni.types.get_experiment_run_input
    import capo_cloudwatchomni.types.get_experiment_run_output
    import capo_cloudwatchomni.types.list_experiment_runs_input
    import capo_cloudwatchomni.types.list_experiment_runs_output
    import capo_cloudwatchomni.types.list_experiments_input
    import capo_cloudwatchomni.types.list_experiments_output
    import capo_cloudwatchomni.types.next_token
    import capo_cloudwatchomni.types.put_experiment_run_results_input
    import capo_cloudwatchomni.types.put_experiment_run_results_output
    import capo_cloudwatchomni.types.reported_run_info
    import capo_cloudwatchomni.types.run_metadata_map
    import capo_cloudwatchomni.types.start_experiment_run_input
    import capo_cloudwatchomni.types.start_experiment_run_output
    import capo_cloudwatchomni.types.stop_experiment_run_input
    import capo_cloudwatchomni.types.stop_experiment_run_output
    import capo_cloudwatchomni.types.tag_map
    import capo_cloudwatchomni.types.target_config
    import capo_cloudwatchomni.types.update_experiment_input
    import capo_cloudwatchomni.types.update_experiment_output
    from capo_cloudwatchomni._services.async_cloud_watch_omni import (
        AsyncCloudWatchOmniClient,
        AsyncCloudWatchOmniClientConfig,
    )
    from capo_cloudwatchomni._services.cloud_watch_omni import (
        CloudWatchOmniClient,
        CloudWatchOmniClientConfig,
    )


class Experiment:
    def __init__(self, service: CloudWatchOmniClient) -> None:
        self._service = service

    def create(
        self,
        *,
        target: "capo_cloudwatchomni.types.experiment_target.ExperimentTarget",
        experiment_type: "capo_cloudwatchomni.types.experiment_type.ExperimentType",
        experiment_config: "capo_cloudwatchomni.types.experiment_config.ExperimentConfig",
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
        name: Optional[
            "capo_cloudwatchomni.types.experiment_name.ExperimentName"
        ] = None,
        description: Optional[
            "capo_cloudwatchomni.types.description.Description"
        ] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
    ) -> "capo_cloudwatchomni.types.create_experiment_output.CreateExperimentOutput":
        """Creates an experiment. An experiment defines the target its runs are tested against and the configuration for its type; each run specifies the dataset it tests and the evaluators it is scored with. The name, description, and configuration can be changed later, but the target and type cannot. Use GetExperiment to retrieve the experiment, ListExperiments to enumerate experiments, UpdateExperiment to modify it, and DeleteExperiment to remove it.

        Args:
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a second experiment.
            name (str, optional): The name of the experiment.
            description (str, optional): An optional description of the experiment. Up to 1,024 characters, with no control characters.
            target (capo_cloudwatchomni.types.experiment_target.ExperimentTarget): The target that the experiment tests, including its service name, environment, and definition. Cannot be changed after the experiment is created.
            experiment_type (capo_cloudwatchomni.types.experiment_type.ExperimentType): The type of the experiment. Cannot be changed after the experiment is created.
            experiment_config (capo_cloudwatchomni.types.experiment_config.ExperimentConfig): The configuration for the experiment's type. Its member must match experimentType: a DATASET experiment takes experimentConfig.dataset. The caller must have iam:PassRole on the execution role, the role must be assumable, and the results log group must exist and use the Standard log class.
            tags (dict[str, str], optional): The tags to associate with the experiment. Tag keys that begin with the reserved `aws:` prefix are rejected with a ValidationException.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a DATASET experiment for an AgentCore Runtime agent
            The following example creates a DATASET experiment that tests an AgentCore Runtime agent. Its runs write their records to the results log group using the execution role. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.create(client_token='3f1b2c4d-5e6f-4a7b-8c9d-0e1f2a3b4c5d', name='Travel agent regression suite', description='Checks booking accuracy before each release.', target={'name': 'Travel agent', 'serviceName': 'travel-agent', 'environment': 'staging', 'definition': {'agentCoreRuntime': {'runtimeArn': 'arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/travel_agent-a1B2c3D4e5'}}}, experiment_type='DATASET', experiment_config={'dataset': {'executionRoleArn': 'arn:aws:iam::123456789012:role/ExperimentExecutionRole', 'resultsLogGroup': '/experiments/travel-agent/results'}}, tags={'team': 'travel'})
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.create_experiment_input.CreateExperimentInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.create_experiment_output.CreateExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_experiment

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_experiment.create_experiment(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.create_experiment_input.CreateExperimentInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.create_experiment_input

            return capo_cloudwatchomni.types.create_experiment_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.create_experiment_output.CreateExperimentOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.create_experiment_output

            return capo_cloudwatchomni.types.create_experiment_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "CreateExperiment",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.create_experiment_input.CreateExperimentInput = {
            "target": target,
            "experiment_type": experiment_type,
            "experiment_config": experiment_config,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def read(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_experiment_output.GetExperimentOutput":
        """Retrieves the details of an experiment by ID. The response includes the experiment's target, type, configuration, run count, latest run, and baseline run. To read the experiment's tags, call ListTagsForResource with its ARN. Use ListExperiments to enumerate experiments.

        Args:
            experiment_id (str): The ID of the experiment.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an experiment
            The following example retrieves an experiment that has three runs. The latest run was reported from a CI build and passed its rule. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.read(experiment_id='exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC')
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.get_experiment_input.GetExperimentInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.get_experiment_output.GetExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment.get_experiment(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.get_experiment_output.GetExperimentOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.get_experiment_output

            return capo_cloudwatchomni.types.get_experiment_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetExperiment", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.get_experiment_input.GetExperimentInput = {
            "experiment_id": experiment_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
        name: Optional[
            "capo_cloudwatchomni.types.experiment_name.ExperimentName"
        ] = None,
        description: Optional[
            "capo_cloudwatchomni.types.description.Description"
        ] = None,
        experiment_config: Optional[
            "capo_cloudwatchomni.types.experiment_config.ExperimentConfig"
        ] = None,
        baseline_run_id: Optional[
            "capo_cloudwatchomni.types.experiment_run_id_or_empty.ExperimentRunIdOrEmpty"
        ] = None,
    ) -> "capo_cloudwatchomni.types.update_experiment_output.UpdateExperimentOutput":
        """Updates an experiment. Only the provided fields are changed; omitted fields are left unchanged. A request must set at least one of name, description, experimentConfig, or baselineRunId, and the target and type cannot be changed. Fails with a ConflictException if experimentConfig is changed while a run is RUNNING or STOPPING. Changes to the name, description, or baseline run are always allowed.

        Args:
            experiment_id (str): The ID of the experiment to update.
            name (str, optional): A new name for the experiment. Omit to leave unchanged.
            description (str, optional): A new description of the experiment. Omit to leave unchanged; an empty string clears it.
            experiment_config (capo_cloudwatchomni.types.experiment_config.ExperimentConfig, optional): A new configuration for the experiment. Omit to leave unchanged. Replaces the configuration in full, and its member must match the experiment's type: a DATASET experiment takes only experimentConfig.dataset. The configuration is validated as in CreateExperiment: a new execution role requires iam:PassRole, the role must be assumable, and the results log group must exist and use the Standard log class. Applies to runs started after the update.
            baseline_run_id (str, optional): The ID of the run to make the experiment's baseline. Omit to leave unchanged; an empty string clears it. The run must be a COMPLETED target run of this experiment. A live control's run is rejected whether or not it has ended, but a run used as another run's historical control is a target run and is accepted. Otherwise fails with a ValidationException. Deleting the baseline run clears the baseline.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Set an experiment's baseline run and description
            The following example makes a completed run the experiment's baseline and changes its description; omitted fields, including the configuration, are left unchanged. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.update(experiment_id='exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC', description='Checks booking accuracy before each release. Baseline is the November release.', baseline_run_id='ci-build-4790')
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.update_experiment_input.UpdateExperimentInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.update_experiment_output.UpdateExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_experiment

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_experiment.update_experiment(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.update_experiment_input.UpdateExperimentInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.update_experiment_input

            return capo_cloudwatchomni.types.update_experiment_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.update_experiment_output.UpdateExperimentOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.update_experiment_output

            return capo_cloudwatchomni.types.update_experiment_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateExperiment",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.update_experiment_input.UpdateExperimentInput = {
            "experiment_id": experiment_id
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if experiment_config is not None:
            input_["experiment_config"] = experiment_config
        if baseline_run_id is not None:
            input_["baseline_run_id"] = baseline_run_id

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_experiment_output.DeleteExperimentOutput":
        """Deletes an experiment and its runs. The runs' stored results and cases are also deleted; records in the caller's log group are kept. Fails with a ConflictException while a run is RUNNING or STOPPING; stop the runs first. Deleting an experiment that does not exist or was already deleted succeeds. A large experiment can take more than one call: while the delete is still in progress, the call fails with a ConflictException (DELETE_IN_PROGRESS), and repeating the call continues it.

        Args:
            experiment_id (str): The ID of the experiment to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an experiment
            The following example deletes an experiment that has no RUNNING or STOPPING runs. The response is empty. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.delete(experiment_id='exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC')
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.delete_experiment_input.DeleteExperimentInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.delete_experiment_output.DeleteExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment.delete_experiment(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteExperiment")
        )
        input_: capo_cloudwatchomni.types.delete_experiment_input.DeleteExperimentInput = {
            "experiment_id": experiment_id
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list(
        self,
        *,
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        experiment_type: Optional[
            "capo_cloudwatchomni.types.experiment_type.ExperimentType"
        ] = None,
        target_service_name: Optional[str] = None,
        created_after: Optional[datetime.datetime] = None,
        created_before: Optional[datetime.datetime] = None,
    ) -> "capo_cloudwatchomni.types.list_experiments_output.ListExperimentsOutput":
        """Lists the experiments in the caller's account. Returns a summary for each experiment, newest first. Results can be filtered by experiment type, target service name, and creation time. An experiment is returned only when it matches every specified filter. Use GetExperiment to retrieve a single experiment's full detail. To find experiments by tag, use the Resource Groups Tagging API.

        Args:
            max_results (int, optional): The maximum number of experiments to return in one page, from 1 to 100. Defaults to 50.
            next_token (str, optional): A token to retrieve the next page of results.
            experiment_type (capo_cloudwatchomni.types.experiment_type.ExperimentType, optional): Filter by experiment type.
            target_service_name (str, optional): Filter by target service name.
            created_after (datetime.datetime, optional): Returns only experiments created after this time.
            created_before (datetime.datetime, optional): Returns only experiments created before this time.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List DATASET experiments
            The following example lists the DATASET experiments. One experiment matches, and there are no more pages. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.list(max_results=10, experiment_type='DATASET')
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.list_experiments_input.ListExperimentsInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.list_experiments_output.ListExperimentsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiments

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiments.list_experiments(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.list_experiments_output.ListExperimentsOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.list_experiments_output

            return capo_cloudwatchomni.types.list_experiments_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ListExperiments", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.list_experiments_input.ListExperimentsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if experiment_type is not None:
            input_["experiment_type"] = experiment_type
        if target_service_name is not None:
            input_["target_service_name"] = target_service_name
        if created_after is not None:
            input_["created_after"] = created_after
        if created_before is not None:
            input_["created_before"] = created_before

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def complete_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.complete_experiment_run_output.CompleteExperimentRunOutput":
        """Completes a run that is reported from the caller's code. Call this after reporting the run's cases with PutExperimentRunResults. The run's status becomes COMPLETED, and the service computes its summary and, when it has a rule, its verdict. Cases that were never reported count as not run. The run record is written to the run's log stream in the experiment's results log group. After the run ends, PutExperimentRunResults calls for it fail with a ConflictException (RUN_TERMINAL).

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run to complete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Complete a reported run
            The following example completes a run reported from the caller's code whose 50 cases were all reported. The run has a rule, so it gets a verdict. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.complete_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821')
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.complete_experiment_run_input.CompleteExperimentRunInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.complete_experiment_run_output.CompleteExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.complete_experiment_run

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.complete_experiment_run.complete_experiment_run(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.complete_experiment_run_output.CompleteExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.complete_experiment_run_output

            return capo_cloudwatchomni.types.complete_experiment_run_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CompleteExperimentRun", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.complete_experiment_run_input.CompleteExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_experiment_run_output.DeleteExperimentRunOutput":
        """Deletes a run that has ended. Also deletes the run's stored results and cases, and the live control run of a target run. Records in the experiment's results log group, in the log stream {experimentId}/{runId}, are kept, so a deleted run's ID cannot be reused: PutExperimentRunResults fails with a ConflictException (RUN_ID_DELETED). Deleting a run that does not exist or was already deleted succeeds, but the experiment must exist. Fails with a ConflictException (RUN_ACTIVE) while the run is RUNNING or STOPPING; stop or complete it first. Also fails with RUN_REFERENCED for a live control run while its target run exists, and for the control of a RUNNING or STOPPING run. A run with many cases can need more than one call: DELETE_IN_PROGRESS means the delete is still in progress, and repeating the call continues it.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to. The experiment must exist.
            run_id (str): The ID of the run to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a run
            The following example deletes a reported run that has ended. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.delete_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821')
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.delete_experiment_run_input.DeleteExperimentRunInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.delete_experiment_run_output.DeleteExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment_run

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment_run.delete_experiment_run(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteExperimentRun")
        )
        input_: capo_cloudwatchomni.types.delete_experiment_run_input.DeleteExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_experiment_run_output.GetExperimentRunOutput":
        """Retrieves the details of a run. The response includes the run's status, progress, case summary, evaluator metrics and, when it has a rule, its verdict and the checks behind it. For a hosted run, it also includes the batch evaluation's progress.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run to retrieve.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a completed hosted run
            The following example returns a hosted run that has completed and passed its rule. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.get_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='run-01JD8M2A4C6E8G0J2K4M6P8R0T')
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.get_experiment_run_input.GetExperimentRunInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.get_experiment_run_output.GetExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment_run

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment_run.get_experiment_run(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.get_experiment_run_output.GetExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.get_experiment_run_output

            return (
                capo_cloudwatchomni.types.get_experiment_run_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetExperimentRun", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.get_experiment_run_input.GetExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_experiment_runs(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
    ) -> (
        "capo_cloudwatchomni.types.list_experiment_runs_output.ListExperimentRunsOutput"
    ):
        """Lists the runs of an experiment. Returns a summary for each run, newest first. Use GetExperimentRun to retrieve a single run's full details.

        Args:
            experiment_id (str): The ID of the experiment to list runs for.
            max_results (int, optional): The maximum number of runs to return in one page, from 1 to 100. Defaults to 50.
            next_token (str, optional): A token to retrieve the next page of results.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List an experiment's runs
            The following example lists the runs of an experiment: a run reported from the caller's code and a hosted run, newest first. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.list_experiment_runs(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', max_results=10)
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.list_experiment_runs_input.ListExperimentRunsInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.list_experiment_runs_output.ListExperimentRunsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiment_runs

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiment_runs.list_experiment_runs(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.list_experiment_runs_output.ListExperimentRunsOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.list_experiment_runs_output

            return (
                capo_cloudwatchomni.types.list_experiment_runs_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ListExperimentRuns", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.list_experiment_runs_input.ListExperimentRunsInput = {
            "experiment_id": experiment_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def put_experiment_run_results(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        results: "capo_cloudwatchomni.types.experiment_case_result_list.ExperimentCaseResultList",
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
        run: Optional[
            "capo_cloudwatchomni.types.reported_run_info.ReportedRunInfo"
        ] = None,
    ) -> "capo_cloudwatchomni.types.put_experiment_run_results_output.PutExperimentRunResultsOutput":
        """Reports a batch of scored cases for a run. Applies to runs reported from the caller's code (REPORTED runs). Each call reports up to 25 cases. The first call with a new runId creates the run and must include the run block. Repeat the call to report more cases, then call CompleteExperimentRun to end the run. Fails with a ConflictException (RUN_TERMINAL) for a run that has ended, and (RUN_ID_DELETED) for the runId of a deleted run. The batch is atomic: an invalid item fails the whole request with a ValidationException that names the item and field (for example, results[3].caseId), and nothing is written. A request is at most 1 MB, and each results item at most 256 KB as canonical JSON. A larger item fails with a ValidationException, and a larger request is rejected before it reaches the API.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run, chosen by the caller. A runId that is new to the experiment creates a run. A call that fails validation does not create the run.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token and identical input return the recorded response. A call that fails validation frees the token, so the corrected batch can be resent with the same token.
            run (capo_cloudwatchomni.types.reported_run_info.ReportedRunInfo, optional): The details of the run. Required on the call that creates the run; optional afterwards, and must match the run when present.
            results (list[capo_cloudwatchomni.types.experiment_case_result.ExperimentCaseResult]): The cases to report: up to 25 distinct cases, written atomically so that all are accepted or none are. Each item is at most 256 KB as canonical JSON.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a reported run and report its first cases
            The following example creates a run reported from the caller's code and reports two cases: one the agent answered, and one where the agent could not be invoked. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.put_experiment_run_results(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821', client_token='ci-build-4821-batch-1', run={'producer': {'kind': 'CUSTOM', 'name': 'release-eval-harness', 'version': '1.4.0', 'externalId': '4821'}, 'evaluators': [{'evaluatorId': 'Builtin.Helpfulness', 'ratingScale': 'NUMERIC'}], 'rule': {'source': 'FILE', 'name': 'release-gate', 'caseCriteria': [{'evaluator': {'evaluatorId': 'Builtin.Helpfulness', 'threshold': {'minScore': 0.7}}}], 'gates': [{'metric': {'passRate': {}}, 'bound': {'min': 0.9}}]}, 'target': {'agentCoreRuntime': {'endpointArn': 'arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production', 'version': '7'}}, 'dataset': {'source': 'FILE', 'name': 'support-faq.jsonl', 'caseCount': 50}, 'metadata': {'gitCommit': '4f9c2e1'}, 'startedAt': '2026-11-10T15:01:58Z'}, results=[{'caseId': 'faq-001', 'sessionId': 'ci-build-4821-faq-001', 'executionStatus': 'COMPLETED', 'turns': [{'traceId': '6f1c2a9e4b7d3f08a5c1e9b2d4f6a8c0', 'input': 'How do I reset my password?', 'output': 'Choose Forgot password on the sign-in page and follow the link that we email you.'}], 'evaluators': [{'evaluatorId': 'Builtin.Helpfulness', 'score': 0.86}]}, {'caseId': 'faq-002', 'executionStatus': 'TARGET_ERROR', 'statusReason': 'TARGET_INVOKE_ERROR', 'turns': [{'input': 'Can I change the email on my account?'}]}])
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.put_experiment_run_results_input.PutExperimentRunResultsInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.put_experiment_run_results_output.PutExperimentRunResultsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.put_experiment_run_results

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.put_experiment_run_results.put_experiment_run_results(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.put_experiment_run_results_input.PutExperimentRunResultsInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.put_experiment_run_results_input

            return capo_cloudwatchomni.types.put_experiment_run_results_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("PutExperimentRunResults", redact_input=_redact_input),
        )
        input_: capo_cloudwatchomni.types.put_experiment_run_results_input.PutExperimentRunResultsInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
            "results": results,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if run is not None:
            input_["run"] = run

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def start_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        evaluators: "capo_cloudwatchomni.types.experiment_evaluator_list.ExperimentEvaluatorList",
        target: "capo_cloudwatchomni.types.target_config.TargetConfig",
        dataset: "capo_cloudwatchomni.types.experiment_run_dataset.ExperimentRunDataset",
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
        rule: Optional[
            "capo_cloudwatchomni.types.experiment_rule.ExperimentRule"
        ] = None,
        control: Optional[
            "capo_cloudwatchomni.types.control_source.ControlSource"
        ] = None,
        metadata: Optional[
            "capo_cloudwatchomni.types.run_metadata_map.RunMetadataMap"
        ] = None,
        description: Optional[
            "capo_cloudwatchomni.types.description.Description"
        ] = None,
    ) -> (
        "capo_cloudwatchomni.types.start_experiment_run_output.StartExperimentRunOutput"
    ):
        """Starts a hosted run of an experiment. The service runs the dataset's cases against the given version of the experiment's target with an Amazon Bedrock AgentCore batch evaluation and scores them with the given evaluators. The run starts as RUNNING and ends as COMPLETED, or as DID_NOT_FINISH when it is stopped or fails. Use GetExperimentRun to check the run's progress. When the run has a rule, it gets a verdict when it ends. A target control starts a second, live control run alongside this one.

        Args:
            experiment_id (str): The ID of the experiment to start the run in.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original run instead of starting another.
            rule (capo_cloudwatchomni.types.experiment_rule.ExperimentRule, optional): An optional rule. When present, the run gets a verdict when it ends.
            evaluators (list[capo_cloudwatchomni.types.experiment_evaluator.ExperimentEvaluator]): The evaluators to score the run with, from 1 to 10 for a hosted run. The run's rule can reference only these evaluators.
            target (capo_cloudwatchomni.types.target_config.TargetConfig): The version of the experiment's target to run. Hosted runs support only agentCoreRuntime.
            dataset (capo_cloudwatchomni.types.experiment_run_dataset.ExperimentRunDataset): The dataset to run, with source AGENTCORE, an id and a published version. Fails with FIELD_REQUIRED without a version, and the version cannot be DRAFT. Omit caseCount and contentHash.
            control (capo_cloudwatchomni.types.control_source.ControlSource, optional): An optional control to compare the run with. A target control starts a second run on the same dataset alongside this one, which uses a second AgentCore batch evaluation and counts toward the experiment's run quota. Required by rules that use vsControl or paired metrics (RULE_CONTROL_REQUIRED).
            metadata (dict[str, str], optional): Additional details about what the run tested, beyond the target and dataset versions.
            description (str, optional): An optional description of the run, up to 1024 characters with no control characters. Cannot be changed after the run starts.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Start a hosted run
            The following example starts a hosted run of an experiment against version 3 of an AgentCore dataset, scored with one evaluator and gated on a 90% pass rate. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.start_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', client_token='release-2026-11-10-hosted', evaluators=[{'evaluatorId': 'Builtin.Helpfulness', 'ratingScale': 'NUMERIC'}], rule={'source': 'INLINE', 'name': 'release-gate', 'caseCriteria': [{'evaluator': {'evaluatorId': 'Builtin.Helpfulness', 'threshold': {'minScore': 0.7}}}], 'gates': [{'metric': {'passRate': {}}, 'bound': {'min': 0.9}}]}, target={'agentCoreRuntime': {'endpointArn': 'arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production'}}, dataset={'source': 'AGENTCORE', 'id': 'support-faq-dataset', 'version': '3'}, metadata={'modelId': 'anthropic.claude-sonnet', 'promptVersion': 'v3'}, description='Release candidate with the v3 support prompt')
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.start_experiment_run_input.StartExperimentRunInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.start_experiment_run_output.StartExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.start_experiment_run

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.start_experiment_run.start_experiment_run(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.start_experiment_run_input.StartExperimentRunInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.start_experiment_run_input

            return (
                capo_cloudwatchomni.types.start_experiment_run_input._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.start_experiment_run_output.StartExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.start_experiment_run_output

            return (
                capo_cloudwatchomni.types.start_experiment_run_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "StartExperimentRun",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.start_experiment_run_input.StartExperimentRunInput = {
            "experiment_id": experiment_id,
            "evaluators": evaluators,
            "target": target,
            "dataset": dataset,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if rule is not None:
            input_["rule"] = rule
        if control is not None:
            input_["control"] = control
        if metadata is not None:
            input_["metadata"] = metadata
        if description is not None:
            input_["description"] = description

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def stop_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[CloudWatchOmniClientConfig] = None,
        detail: Optional["capo_cloudwatchomni.types.detail_text.DetailText"] = None,
    ) -> "capo_cloudwatchomni.types.stop_experiment_run_output.StopExperimentRunOutput":
        """Stops a run. Applies to runs reported from the caller's code and to hosted runs. The run ends as DID_NOT_FINISH with statusReason STOPPED; a hosted run is STOPPING until its batch evaluation has stopped. Stopping a run that is STOPPING or has ended returns its current state. Fails with a ConflictException (RUN_TERMINAL) while a CompleteExperimentRun call is finishing the run; retry CompleteExperimentRun instead.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run to stop.
            detail (str, optional): An optional reason for stopping the run, stored as the run's statusDetail. For example, "agent unreachable after 5 consecutive errors".

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Stop a reported run
            The following example stops a run reported from the caller's code after the agent under test became unreachable. The run ends as DID_NOT_FINISH, and cases that were never reported count as not run. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> client.stop_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821', detail='agent unreachable after 5 consecutive errors')
        """

        def _handler(
            req: "OperationRequest[capo_cloudwatchomni.types.stop_experiment_run_input.StopExperimentRunInput]",
        ) -> OperationResponse[
            "capo_cloudwatchomni.types.stop_experiment_run_output.StopExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.stop_experiment_run

            output, http_response = (
                capo_cloudwatchomni._operations.cloud_watch_omni_frontend.stop_experiment_run.stop_experiment_run(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.stop_experiment_run_input.StopExperimentRunInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.stop_experiment_run_input

            return (
                capo_cloudwatchomni.types.stop_experiment_run_input._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.stop_experiment_run_output.StopExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.stop_experiment_run_output

            return (
                capo_cloudwatchomni.types.stop_experiment_run_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "StopExperimentRun",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.stop_experiment_run_input.StopExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }
        if detail is not None:
            input_["detail"] = detail

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncExperiment:
    def __init__(self, service: AsyncCloudWatchOmniClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        target: "capo_cloudwatchomni.types.experiment_target.ExperimentTarget",
        experiment_type: "capo_cloudwatchomni.types.experiment_type.ExperimentType",
        experiment_config: "capo_cloudwatchomni.types.experiment_config.ExperimentConfig",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
        name: Optional[
            "capo_cloudwatchomni.types.experiment_name.ExperimentName"
        ] = None,
        description: Optional[
            "capo_cloudwatchomni.types.description.Description"
        ] = None,
        tags: Optional["capo_cloudwatchomni.types.tag_map.TagMap"] = None,
    ) -> "capo_cloudwatchomni.types.create_experiment_output.CreateExperimentOutput":
        """Creates an experiment. An experiment defines the target its runs are tested against and the configuration for its type; each run specifies the dataset it tests and the evaluators it is scored with. The name, description, and configuration can be changed later, but the target and type cannot. Use GetExperiment to retrieve the experiment, ListExperiments to enumerate experiments, UpdateExperiment to modify it, and DeleteExperiment to remove it.

        Args:
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original result instead of creating a second experiment.
            name (str, optional): The name of the experiment.
            description (str, optional): An optional description of the experiment. Up to 1,024 characters, with no control characters.
            target (capo_cloudwatchomni.types.experiment_target.ExperimentTarget): The target that the experiment tests, including its service name, environment, and definition. Cannot be changed after the experiment is created.
            experiment_type (capo_cloudwatchomni.types.experiment_type.ExperimentType): The type of the experiment. Cannot be changed after the experiment is created.
            experiment_config (capo_cloudwatchomni.types.experiment_config.ExperimentConfig): The configuration for the experiment's type. Its member must match experimentType: a DATASET experiment takes experimentConfig.dataset. The caller must have iam:PassRole on the execution role, the role must be assumable, and the results log group must exist and use the Standard log class.
            tags (dict[str, str], optional): The tags to associate with the experiment. Tag keys that begin with the reserved `aws:` prefix are rejected with a ValidationException.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a DATASET experiment for an AgentCore Runtime agent
            The following example creates a DATASET experiment that tests an AgentCore Runtime agent. Its runs write their records to the results log group using the execution role. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.create(client_token='3f1b2c4d-5e6f-4a7b-8c9d-0e1f2a3b4c5d', name='Travel agent regression suite', description='Checks booking accuracy before each release.', target={'name': 'Travel agent', 'serviceName': 'travel-agent', 'environment': 'staging', 'definition': {'agentCoreRuntime': {'runtimeArn': 'arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/travel_agent-a1B2c3D4e5'}}}, experiment_type='DATASET', experiment_config={'dataset': {'executionRoleArn': 'arn:aws:iam::123456789012:role/ExperimentExecutionRole', 'resultsLogGroup': '/experiments/travel-agent/results'}}, tags={'team': 'travel'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.create_experiment_input.CreateExperimentInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.create_experiment_output.CreateExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_experiment

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.create_experiment.async_create_experiment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.create_experiment_input.CreateExperimentInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.create_experiment_input

            return capo_cloudwatchomni.types.create_experiment_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.create_experiment_output.CreateExperimentOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.create_experiment_output

            return capo_cloudwatchomni.types.create_experiment_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "CreateExperiment",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.create_experiment_input.CreateExperimentInput = {
            "target": target,
            "experiment_type": experiment_type,
            "experiment_config": experiment_config,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def read(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_experiment_output.GetExperimentOutput":
        """Retrieves the details of an experiment by ID. The response includes the experiment's target, type, configuration, run count, latest run, and baseline run. To read the experiment's tags, call ListTagsForResource with its ARN. Use ListExperiments to enumerate experiments.

        Args:
            experiment_id (str): The ID of the experiment.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get an experiment
            The following example retrieves an experiment that has three runs. The latest run was reported from a CI build and passed its rule. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.read(experiment_id='exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_experiment_input.GetExperimentInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_experiment_output.GetExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment.async_get_experiment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.get_experiment_output.GetExperimentOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.get_experiment_output

            return capo_cloudwatchomni.types.get_experiment_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetExperiment", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.get_experiment_input.GetExperimentInput = {
            "experiment_id": experiment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        name: Optional[
            "capo_cloudwatchomni.types.experiment_name.ExperimentName"
        ] = None,
        description: Optional[
            "capo_cloudwatchomni.types.description.Description"
        ] = None,
        experiment_config: Optional[
            "capo_cloudwatchomni.types.experiment_config.ExperimentConfig"
        ] = None,
        baseline_run_id: Optional[
            "capo_cloudwatchomni.types.experiment_run_id_or_empty.ExperimentRunIdOrEmpty"
        ] = None,
    ) -> "capo_cloudwatchomni.types.update_experiment_output.UpdateExperimentOutput":
        """Updates an experiment. Only the provided fields are changed; omitted fields are left unchanged. A request must set at least one of name, description, experimentConfig, or baselineRunId, and the target and type cannot be changed. Fails with a ConflictException if experimentConfig is changed while a run is RUNNING or STOPPING. Changes to the name, description, or baseline run are always allowed.

        Args:
            experiment_id (str): The ID of the experiment to update.
            name (str, optional): A new name for the experiment. Omit to leave unchanged.
            description (str, optional): A new description of the experiment. Omit to leave unchanged; an empty string clears it.
            experiment_config (capo_cloudwatchomni.types.experiment_config.ExperimentConfig, optional): A new configuration for the experiment. Omit to leave unchanged. Replaces the configuration in full, and its member must match the experiment's type: a DATASET experiment takes only experimentConfig.dataset. The configuration is validated as in CreateExperiment: a new execution role requires iam:PassRole, the role must be assumable, and the results log group must exist and use the Standard log class. Applies to runs started after the update.
            baseline_run_id (str, optional): The ID of the run to make the experiment's baseline. Omit to leave unchanged; an empty string clears it. The run must be a COMPLETED target run of this experiment. A live control's run is rejected whether or not it has ended, but a run used as another run's historical control is a target run and is accepted. Otherwise fails with a ValidationException. Deleting the baseline run clears the baseline.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Set an experiment's baseline run and description
            The following example makes a completed run the experiment's baseline and changes its description; omitted fields, including the configuration, are left unchanged. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.update(experiment_id='exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC', description='Checks booking accuracy before each release. Baseline is the November release.', baseline_run_id='ci-build-4790')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.update_experiment_input.UpdateExperimentInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.update_experiment_output.UpdateExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_experiment

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.update_experiment.async_update_experiment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.update_experiment_input.UpdateExperimentInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.update_experiment_input

            return capo_cloudwatchomni.types.update_experiment_input._redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.update_experiment_output.UpdateExperimentOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.update_experiment_output

            return capo_cloudwatchomni.types.update_experiment_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "UpdateExperiment",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.update_experiment_input.UpdateExperimentInput = {
            "experiment_id": experiment_id
        }
        if name is not None:
            input_["name"] = name
        if description is not None:
            input_["description"] = description
        if experiment_config is not None:
            input_["experiment_config"] = experiment_config
        if baseline_run_id is not None:
            input_["baseline_run_id"] = baseline_run_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_experiment_output.DeleteExperimentOutput":
        """Deletes an experiment and its runs. The runs' stored results and cases are also deleted; records in the caller's log group are kept. Fails with a ConflictException while a run is RUNNING or STOPPING; stop the runs first. Deleting an experiment that does not exist or was already deleted succeeds. A large experiment can take more than one call: while the delete is still in progress, the call fails with a ConflictException (DELETE_IN_PROGRESS), and repeating the call continues it.

        Args:
            experiment_id (str): The ID of the experiment to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete an experiment
            The following example deletes an experiment that has no RUNNING or STOPPING runs. The response is empty. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete(experiment_id='exp-01JC8Z5V7Q3M9K2T4R6W8Y0ABC')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_experiment_input.DeleteExperimentInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_experiment_output.DeleteExperimentOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment.async_delete_experiment(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteExperiment")
        )
        input_: capo_cloudwatchomni.types.delete_experiment_input.DeleteExperimentInput = {
            "experiment_id": experiment_id
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list(
        self,
        *,
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
        experiment_type: Optional[
            "capo_cloudwatchomni.types.experiment_type.ExperimentType"
        ] = None,
        target_service_name: Optional[str] = None,
        created_after: Optional[datetime.datetime] = None,
        created_before: Optional[datetime.datetime] = None,
    ) -> "capo_cloudwatchomni.types.list_experiments_output.ListExperimentsOutput":
        """Lists the experiments in the caller's account. Returns a summary for each experiment, newest first. Results can be filtered by experiment type, target service name, and creation time. An experiment is returned only when it matches every specified filter. Use GetExperiment to retrieve a single experiment's full detail. To find experiments by tag, use the Resource Groups Tagging API.

        Args:
            max_results (int, optional): The maximum number of experiments to return in one page, from 1 to 100. Defaults to 50.
            next_token (str, optional): A token to retrieve the next page of results.
            experiment_type (capo_cloudwatchomni.types.experiment_type.ExperimentType, optional): Filter by experiment type.
            target_service_name (str, optional): Filter by target service name.
            created_after (datetime.datetime, optional): Returns only experiments created after this time.
            created_before (datetime.datetime, optional): Returns only experiments created before this time.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List DATASET experiments
            The following example lists the DATASET experiments. One experiment matches, and there are no more pages. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list(max_results=10, experiment_type='DATASET')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_experiments_input.ListExperimentsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_experiments_output.ListExperimentsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiments

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiments.async_list_experiments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.list_experiments_output.ListExperimentsOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.list_experiments_output

            return capo_cloudwatchomni.types.list_experiments_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ListExperiments", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.list_experiments_input.ListExperimentsInput = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if experiment_type is not None:
            input_["experiment_type"] = experiment_type
        if target_service_name is not None:
            input_["target_service_name"] = target_service_name
        if created_after is not None:
            input_["created_after"] = created_after
        if created_before is not None:
            input_["created_before"] = created_before

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def complete_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.complete_experiment_run_output.CompleteExperimentRunOutput":
        """Completes a run that is reported from the caller's code. Call this after reporting the run's cases with PutExperimentRunResults. The run's status becomes COMPLETED, and the service computes its summary and, when it has a rule, its verdict. Cases that were never reported count as not run. The run record is written to the run's log stream in the experiment's results log group. After the run ends, PutExperimentRunResults calls for it fail with a ConflictException (RUN_TERMINAL).

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run to complete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Complete a reported run
            The following example completes a run reported from the caller's code whose 50 cases were all reported. The run has a rule, so it gets a verdict. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.complete_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.complete_experiment_run_input.CompleteExperimentRunInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.complete_experiment_run_output.CompleteExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.complete_experiment_run

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.complete_experiment_run.async_complete_experiment_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.complete_experiment_run_output.CompleteExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.complete_experiment_run_output

            return capo_cloudwatchomni.types.complete_experiment_run_output._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CompleteExperimentRun", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.complete_experiment_run_input.CompleteExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.delete_experiment_run_output.DeleteExperimentRunOutput":
        """Deletes a run that has ended. Also deletes the run's stored results and cases, and the live control run of a target run. Records in the experiment's results log group, in the log stream {experimentId}/{runId}, are kept, so a deleted run's ID cannot be reused: PutExperimentRunResults fails with a ConflictException (RUN_ID_DELETED). Deleting a run that does not exist or was already deleted succeeds, but the experiment must exist. Fails with a ConflictException (RUN_ACTIVE) while the run is RUNNING or STOPPING; stop or complete it first. Also fails with RUN_REFERENCED for a live control run while its target run exists, and for the control of a RUNNING or STOPPING run. A run with many cases can need more than one call: DELETE_IN_PROGRESS means the delete is still in progress, and repeating the call continues it.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to. The experiment must exist.
            run_id (str): The ID of the run to delete.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Delete a run
            The following example deletes a reported run that has ended. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.delete_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.delete_experiment_run_input.DeleteExperimentRunInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.delete_experiment_run_output.DeleteExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment_run

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.delete_experiment_run.async_delete_experiment_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteExperimentRun")
        )
        input_: capo_cloudwatchomni.types.delete_experiment_run_input.DeleteExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
    ) -> "capo_cloudwatchomni.types.get_experiment_run_output.GetExperimentRunOutput":
        """Retrieves the details of a run. The response includes the run's status, progress, case summary, evaluator metrics and, when it has a rule, its verdict and the checks behind it. For a hosted run, it also includes the batch evaluation's progress.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run to retrieve.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Get a completed hosted run
            The following example returns a hosted run that has completed and passed its rule. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.get_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='run-01JD8M2A4C6E8G0J2K4M6P8R0T')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.get_experiment_run_input.GetExperimentRunInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.get_experiment_run_output.GetExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment_run

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.get_experiment_run.async_get_experiment_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.get_experiment_run_output.GetExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.get_experiment_run_output

            return (
                capo_cloudwatchomni.types.get_experiment_run_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("GetExperimentRun", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.get_experiment_run_input.GetExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_experiment_runs(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_cloudwatchomni.types.next_token.NextToken"] = None,
    ) -> (
        "capo_cloudwatchomni.types.list_experiment_runs_output.ListExperimentRunsOutput"
    ):
        """Lists the runs of an experiment. Returns a summary for each run, newest first. Use GetExperimentRun to retrieve a single run's full details.

        Args:
            experiment_id (str): The ID of the experiment to list runs for.
            max_results (int, optional): The maximum number of runs to return in one page, from 1 to 100. Defaults to 50.
            next_token (str, optional): A token to retrieve the next page of results.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            List an experiment's runs
            The following example lists the runs of an experiment: a run reported from the caller's code and a hosted run, newest first. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.list_experiment_runs(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', max_results=10)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.list_experiment_runs_input.ListExperimentRunsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.list_experiment_runs_output.ListExperimentRunsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiment_runs

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.list_experiment_runs.async_list_experiment_runs(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_cloudwatchomni.types.list_experiment_runs_output.ListExperimentRunsOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.list_experiment_runs_output

            return (
                capo_cloudwatchomni.types.list_experiment_runs_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("ListExperimentRuns", redact_output=_redact_output),
        )
        input_: capo_cloudwatchomni.types.list_experiment_runs_input.ListExperimentRunsInput = {
            "experiment_id": experiment_id
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_experiment_run_results(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        results: "capo_cloudwatchomni.types.experiment_case_result_list.ExperimentCaseResultList",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
        run: Optional[
            "capo_cloudwatchomni.types.reported_run_info.ReportedRunInfo"
        ] = None,
    ) -> "capo_cloudwatchomni.types.put_experiment_run_results_output.PutExperimentRunResultsOutput":
        """Reports a batch of scored cases for a run. Applies to runs reported from the caller's code (REPORTED runs). Each call reports up to 25 cases. The first call with a new runId creates the run and must include the run block. Repeat the call to report more cases, then call CompleteExperimentRun to end the run. Fails with a ConflictException (RUN_TERMINAL) for a run that has ended, and (RUN_ID_DELETED) for the runId of a deleted run. The batch is atomic: an invalid item fails the whole request with a ValidationException that names the item and field (for example, results[3].caseId), and nothing is written. A request is at most 1 MB, and each results item at most 256 KB as canonical JSON. A larger item fails with a ValidationException, and a larger request is rejected before it reaches the API.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run, chosen by the caller. A runId that is new to the experiment creates a run. A call that fails validation does not create the run.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token and identical input return the recorded response. A call that fails validation frees the token, so the corrected batch can be resent with the same token.
            run (capo_cloudwatchomni.types.reported_run_info.ReportedRunInfo, optional): The details of the run. Required on the call that creates the run; optional afterwards, and must match the run when present.
            results (list[capo_cloudwatchomni.types.experiment_case_result.ExperimentCaseResult]): The cases to report: up to 25 distinct cases, written atomically so that all are accepted or none are. Each item is at most 256 KB as canonical JSON.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Create a reported run and report its first cases
            The following example creates a run reported from the caller's code and reports two cases: one the agent answered, and one where the agent could not be invoked. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.put_experiment_run_results(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821', client_token='ci-build-4821-batch-1', run={'producer': {'kind': 'CUSTOM', 'name': 'release-eval-harness', 'version': '1.4.0', 'externalId': '4821'}, 'evaluators': [{'evaluatorId': 'Builtin.Helpfulness', 'ratingScale': 'NUMERIC'}], 'rule': {'source': 'FILE', 'name': 'release-gate', 'caseCriteria': [{'evaluator': {'evaluatorId': 'Builtin.Helpfulness', 'threshold': {'minScore': 0.7}}}], 'gates': [{'metric': {'passRate': {}}, 'bound': {'min': 0.9}}]}, 'target': {'agentCoreRuntime': {'endpointArn': 'arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production', 'version': '7'}}, 'dataset': {'source': 'FILE', 'name': 'support-faq.jsonl', 'caseCount': 50}, 'metadata': {'gitCommit': '4f9c2e1'}, 'startedAt': '2026-11-10T15:01:58Z'}, results=[{'caseId': 'faq-001', 'sessionId': 'ci-build-4821-faq-001', 'executionStatus': 'COMPLETED', 'turns': [{'traceId': '6f1c2a9e4b7d3f08a5c1e9b2d4f6a8c0', 'input': 'How do I reset my password?', 'output': 'Choose Forgot password on the sign-in page and follow the link that we email you.'}], 'evaluators': [{'evaluatorId': 'Builtin.Helpfulness', 'score': 0.86}]}, {'caseId': 'faq-002', 'executionStatus': 'TARGET_ERROR', 'statusReason': 'TARGET_INVOKE_ERROR', 'turns': [{'input': 'Can I change the email on my account?'}]}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.put_experiment_run_results_input.PutExperimentRunResultsInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.put_experiment_run_results_output.PutExperimentRunResultsOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.put_experiment_run_results

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.put_experiment_run_results.async_put_experiment_run_results(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.put_experiment_run_results_input.PutExperimentRunResultsInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.put_experiment_run_results_input

            return capo_cloudwatchomni.types.put_experiment_run_results_input._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("PutExperimentRunResults", redact_input=_redact_input),
        )
        input_: capo_cloudwatchomni.types.put_experiment_run_results_input.PutExperimentRunResultsInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
            "results": results,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if run is not None:
            input_["run"] = run

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        evaluators: "capo_cloudwatchomni.types.experiment_evaluator_list.ExperimentEvaluatorList",
        target: "capo_cloudwatchomni.types.target_config.TargetConfig",
        dataset: "capo_cloudwatchomni.types.experiment_run_dataset.ExperimentRunDataset",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        client_token: Optional[
            "capo_cloudwatchomni.types.client_token.ClientToken"
        ] = None,
        rule: Optional[
            "capo_cloudwatchomni.types.experiment_rule.ExperimentRule"
        ] = None,
        control: Optional[
            "capo_cloudwatchomni.types.control_source.ControlSource"
        ] = None,
        metadata: Optional[
            "capo_cloudwatchomni.types.run_metadata_map.RunMetadataMap"
        ] = None,
        description: Optional[
            "capo_cloudwatchomni.types.description.Description"
        ] = None,
    ) -> (
        "capo_cloudwatchomni.types.start_experiment_run_output.StartExperimentRunOutput"
    ):
        """Starts a hosted run of an experiment. The service runs the dataset's cases against the given version of the experiment's target with an Amazon Bedrock AgentCore batch evaluation and scores them with the given evaluators. The run starts as RUNNING and ends as COMPLETED, or as DID_NOT_FINISH when it is stopped or fails. Use GetExperimentRun to check the run's progress. When the run has a rule, it gets a verdict when it ends. A target control starts a second, live control run alongside this one.

        Args:
            experiment_id (str): The ID of the experiment to start the run in.
            client_token (str, optional): Idempotency token for safe retries. Repeated requests with the same token return the original run instead of starting another.
            rule (capo_cloudwatchomni.types.experiment_rule.ExperimentRule, optional): An optional rule. When present, the run gets a verdict when it ends.
            evaluators (list[capo_cloudwatchomni.types.experiment_evaluator.ExperimentEvaluator]): The evaluators to score the run with, from 1 to 10 for a hosted run. The run's rule can reference only these evaluators.
            target (capo_cloudwatchomni.types.target_config.TargetConfig): The version of the experiment's target to run. Hosted runs support only agentCoreRuntime.
            dataset (capo_cloudwatchomni.types.experiment_run_dataset.ExperimentRunDataset): The dataset to run, with source AGENTCORE, an id and a published version. Fails with FIELD_REQUIRED without a version, and the version cannot be DRAFT. Omit caseCount and contentHash.
            control (capo_cloudwatchomni.types.control_source.ControlSource, optional): An optional control to compare the run with. A target control starts a second run on the same dataset alongside this one, which uses a second AgentCore batch evaluation and counts toward the experiment's run quota. Required by rules that use vsControl or paired metrics (RULE_CONTROL_REQUIRED).
            metadata (dict[str, str], optional): Additional details about what the run tested, beyond the target and dataset versions.
            description (str, optional): An optional description of the run, up to 1024 characters with no control characters. Cannot be changed after the run starts.

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: A service quota was exceeded.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Start a hosted run
            The following example starts a hosted run of an experiment against version 3 of an AgentCore dataset, scored with one evaluator and gated on a 90% pass rate. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.start_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', client_token='release-2026-11-10-hosted', evaluators=[{'evaluatorId': 'Builtin.Helpfulness', 'ratingScale': 'NUMERIC'}], rule={'source': 'INLINE', 'name': 'release-gate', 'caseCriteria': [{'evaluator': {'evaluatorId': 'Builtin.Helpfulness', 'threshold': {'minScore': 0.7}}}], 'gates': [{'metric': {'passRate': {}}, 'bound': {'min': 0.9}}]}, target={'agentCoreRuntime': {'endpointArn': 'arn:aws:bedrock-agentcore:us-east-1:123456789012:runtime/support_agent-a1B2c3D4e5/runtime-endpoint/production'}}, dataset={'source': 'AGENTCORE', 'id': 'support-faq-dataset', 'version': '3'}, metadata={'modelId': 'anthropic.claude-sonnet', 'promptVersion': 'v3'}, description='Release candidate with the v3 support prompt')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.start_experiment_run_input.StartExperimentRunInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.start_experiment_run_output.StartExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.start_experiment_run

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.start_experiment_run.async_start_experiment_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.start_experiment_run_input.StartExperimentRunInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.start_experiment_run_input

            return (
                capo_cloudwatchomni.types.start_experiment_run_input._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.start_experiment_run_output.StartExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.start_experiment_run_output

            return (
                capo_cloudwatchomni.types.start_experiment_run_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "StartExperimentRun",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.start_experiment_run_input.StartExperimentRunInput = {
            "experiment_id": experiment_id,
            "evaluators": evaluators,
            "target": target,
            "dataset": dataset,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if rule is not None:
            input_["rule"] = rule
        if control is not None:
            input_["control"] = control
        if metadata is not None:
            input_["metadata"] = metadata
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def stop_experiment_run(
        self,
        *,
        experiment_id: "capo_cloudwatchomni.types.experiment_id.ExperimentId",
        run_id: "capo_cloudwatchomni.types.experiment_run_id.ExperimentRunId",
        config_overrides: Optional[AsyncCloudWatchOmniClientConfig] = None,
        detail: Optional["capo_cloudwatchomni.types.detail_text.DetailText"] = None,
    ) -> "capo_cloudwatchomni.types.stop_experiment_run_output.StopExperimentRunOutput":
        """Stops a run. Applies to runs reported from the caller's code and to hosted runs. The run ends as DID_NOT_FINISH with statusReason STOPPED; a hosted run is STOPPING until its batch evaluation has stopped. Stopping a run that is STOPPING or has ended returns its current state. Fails with a ConflictException (RUN_TERMINAL) while a CompleteExperimentRun call is finishing the run; retry CompleteExperimentRun instead.

        Args:
            experiment_id (str): The ID of the experiment the run belongs to.
            run_id (str): The ID of the run to stop.
            detail (str, optional): An optional reason for stopping the run, stored as the run's statusDetail. For example, "agent unreachable after 5 consecutive errors".

        Raises:
            capo_cloudwatchomni.errors.access_denied_exception.AccessDeniedException: The caller is not authorized to perform this action.
            capo_cloudwatchomni.errors.conflict_exception.ConflictException: The operation could not be completed because of a conflict with the current state of the resource.
            capo_cloudwatchomni.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_cloudwatchomni.errors.resource_not_found_exception.ResourceNotFoundException: The specified resource does not exist.
            capo_cloudwatchomni.errors.throttling_exception.ThrottlingException: The request was throttled due to exceeding the allowed request rate.
            capo_cloudwatchomni.errors.validation_exception.ValidationException: A parameter is specified incorrectly.
            capo_cloudwatchomni.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Stop a reported run
            The following example stops a run reported from the caller's code after the agent under test became unreachable. The run ends as DID_NOT_FINISH, and cases that were never reported count as not run. Payloads are shown as JSON; on the wire they are CBOR-encoded.

            >>> await client.stop_experiment_run(experiment_id='exp-01JD8K3M5N7P9Q2R4S6T8V0W1X', run_id='ci-build-4821', detail='agent unreachable after 5 consecutive errors')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_cloudwatchomni.types.stop_experiment_run_input.StopExperimentRunInput]",
        ) -> AsyncOperationResponse[
            "capo_cloudwatchomni.types.stop_experiment_run_output.StopExperimentRunOutput"
        ]:
            import capo_cloudwatchomni._operations.cloud_watch_omni_frontend.stop_experiment_run

            (
                output,
                http_response,
            ) = await capo_cloudwatchomni._operations.cloud_watch_omni_frontend.stop_experiment_run.async_stop_experiment_run(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_cloudwatchomni.types.stop_experiment_run_input.StopExperimentRunInput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.stop_experiment_run_input

            return (
                capo_cloudwatchomni.types.stop_experiment_run_input._redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_cloudwatchomni.types.stop_experiment_run_output.StopExperimentRunOutput",
        ) -> dict[str, Any]:
            import capo_cloudwatchomni.types.stop_experiment_run_output

            return (
                capo_cloudwatchomni.types.stop_experiment_run_output._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "StopExperimentRun",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_cloudwatchomni.types.stop_experiment_run_input.StopExperimentRunInput = {
            "experiment_id": experiment_id,
            "run_id": run_id,
        }
        if detail is not None:
            input_["detail"] = detail

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

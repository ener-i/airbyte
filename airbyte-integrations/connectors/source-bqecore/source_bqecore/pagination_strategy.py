#
# Copyright (c) 2023 Airbyte, Inc., all rights reserved.
#


from dataclasses import InitVar, dataclass
from typing import Any, List, Mapping, Optional

import requests

from airbyte_cdk.sources.declarative.requesters.paginators.strategies.pagination_strategy import PaginationStrategy
from airbyte_cdk.sources.declarative.types import Config, Record


@dataclass
class BQECorePaginationStrategy(PaginationStrategy):
    config: Config
    parameters: InitVar[Mapping[str, Any]]
    start_from_page: int = 1

    def __post_init__(self, parameters: Mapping[str, Any]):
        self._path = parameters.get("path")
        self._page = self.start_from_page
        self._page_size = 100 if parameters.get("expand") else 1000

    @property
    def initial_token(self) -> Optional[Any]:
        return f"1,{self._page_size}"

    def next_page_token(self, response: requests.Response, last_records: List[Record]) -> Optional[Any]:
        print(len(last_records), self._page_size, response.status_code, self._page)
        if (len(last_records) < self._page_size) or len(last_records) == 0 or response.status_code == 204:
            print("No more pages", response.status_code)
            return None
        else:
            print(self._path)
            print(f"Fetching page {self._page}, {self._page_size}")
            self._page += 1
            return f"{self._page},{self._page_size}"

    def reset(self) -> None:
        self._page = self.start_from_page
        
    def get_page_size(self) -> Optional[int]:
        return self._page_size


# version: "0.29.0"

# definitions:
#   selector:
#     type: RecordSelector
#     extractor:
#       type: DpathExtractor
#       field_path: []
#   requester:
#     type: HttpRequester
#     url_base: "https://api.bqecore.com/api"
#     http_method: "GET"
#     request_options_provider:
#       request_paramaters:
#       where: "lastUpdated >= '{{ stream_interval.start_time or config['start_date'] }}'"
#     authenticator:
#       type: OAuthAuthenticator
#       client_id: "{{ config['client_id'] }}"
#       grant_type: refresh_token
#       client_secret: "{{ config['client_secret'] }}"
#       refresh_token: "{{ config['client_refresh_token'] }}"
#       refresh_request_body:
#         client_id: "{{ config['client_id'] }}"
#         grant_type: refresh_token
#         client_secret: "{{ config['client_secret'] }}"
#         refresh_token: "{{ config['client_refresh_token'] }}"
#       token_refresh_endpoint: https://api-identity.bqecore.com/idp/connect/token
#     error_handler:
#       type: CompositeErrorHandler
#       error_handlers:
#         - type: DefaultErrorHandler
#           backoff_strategies:
#             - type: WaitTimeFromHeader
#               header: Retry-After
#           response_filters:
#             - type: HttpResponseFilter
#               action: RETRY
#               http_codes:
#                 - 429
#   retriever:
#     type: SimpleRetriever
#     record_selector:
#       $ref: "#/definitions/selector"
#     paginator:
#       type: DefaultPaginator
#       pagination_strategy:
#         type: CustomPaginationStrategy
#         class_name: "source_bqecore.pagination_strategy.BQECorePaginationStrategy"
#       page_token_option:
#         type: RequestOption
#         inject_into: request_parameter
#         field_name: page
#     requester:
#       $ref: "#/definitions/requester"
#   base_stream:
#     type: DeclarativeStream
#     retriever:
#       $ref: "#/definitions/retriever"
#     incremental_sync:
#       type: CustomIncrementalSync
#       class_name: "source_bqecore.components.CustomDatetimeBasedCursor"
#       cursor_field: lastUpdated
#       datetime_format: "%Y-%m-%d"
#       cursor_datetime_formats:
#         - "%Y-%m-%d"
#         - "%Y-%m-%dT%H:%M:%S"
#         - "%Y-%m-%dT%H:%M:%S.%f"
#       start_datetime:
#         datetime: "{{ format_datetime(config['start_date'], '%Y-%m-%d') }}"
#       # start_time_option:
#       #   inject_into: request_parameter
#       #   field_name: from
#       #   type: RequestOption
#       # end_datetime:
#       #   datetime: "{{ now_utc().strftime('%Y-%m-%d') }}"
#       # end_time_option:
#       #   inject_into: request_parameter
#       #   field_name: to
#       #   type: RequestOption
#   account_stream:
#     $ref: "#/definitions/base_stream"
#     name: account
#     primary_key: "id"
#     $parameters:
#       path: "/account"

#   timeentry_stream:
#     $ref: "#/definitions/base_stream"
#     name: timeentry
#     primary_key: "id"
#     $parameters:
#       path: "/timeentry"

#   project_stream:
#     $ref: "#/definitions/base_stream"
#     name: project
#     primary_key: "id"
#     requester:
#       $ref: "#/definitions/requester"
#     $parameters:
#       path: "/project"
#       expand: "customFields"
#     request_parameters:
#       expand: "customFields"

# streams:
#   # - "#/definitions/timeentry_stream"
#   - "#/definitions/project_stream"
#   # - "#/definitions/account_stream"

# check:
#   type: CheckStream
#   stream_names:
#     - "account"
#     - "project"
#     - "timeentry"

# spec:
#   type: Spec
#   documentation_url: https://docs.airbyte.com/integrations/sources/bqecore-simple
#   connection_specification:
#     title: Bqecore Simple Spec
#     type: object
#     required:
#       - client_id
#       - client_secret
#       - client_refresh_token
#     additionalProperties: true
#     properties:
#       start_date:
#         title: Date-From Filter
#         type: string
#         description: Date time filter for incremental filter, Specify which date to extract from.
#         pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}Z$
#         examples:
#           - "2022-03-01T00:00:00Z"
#         format: "date-time"
#       client_id:
#         type: string
#         title: Client ID
#         airbyte_secret: true
#         order: 0
#       client_secret:
#         type: string
#         title: Client secret
#         airbyte_secret: true
#         order: 1
#       client_refresh_token:
#         type: string
#         title: Refresh token
#         airbyte_secret: true
#         order: 2

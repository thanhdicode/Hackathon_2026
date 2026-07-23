from __future__ import annotations

from enum import Enum


class LocalizationSignalType(str, Enum):
    DOM_ELEMENT = "dom_element"
    ACCESSIBILITY_NODE = "accessibility_node"
    REACT_COMPONENT_TRACE = "react_component_trace"
    SOURCE_MAP = "source_map"
    CONSOLE_STACK_TRACE = "console_stack_trace"
    NETWORK_REQUEST = "network_request"
    API_ROUTE = "api_route"
    BACKEND_HANDLER = "backend_handler"
    SERVICE_FUNCTION = "service_function"
    DATABASE_OPERATION = "database_operation"
    GRAPHIFY_CALL_PATH = "graphify_call_path"
    AST_SYMBOL = "ast_symbol"
    GIT_DIFF = "git_diff"
    GIT_BLAME = "git_blame"
    TEST_OWNERSHIP = "test_ownership"
    ERROR_PATTERN = "error_pattern"

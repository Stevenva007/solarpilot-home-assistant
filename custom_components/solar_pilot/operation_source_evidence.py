"""Closed retained source semantics, without device identities or task claims.

The original SDK's DeviceAction describes specialStatus, including its OFF
value. The split mapping has a distinct capture-time contract. Neither proof
rewrites historical values, proves physical global OFF or grants control.
"""
from __future__ import annotations

import ast
import builtins
import hashlib
import inspect
import math
import re
import sys
import textwrap
from types import CodeType

from .const import AQUAREA_INTEGRATION_DOMAINS

CONTRACT_ID = "aioaquarea_ng_1_3_1_special_status"
# Only old stored records lack capability evidence. These labels validate that
# old historical format; they never admit a current loaded provider.
_LEGACY_SPECIAL_STATUS_VERSIONS = frozenset({"1.5.2", "1.5.3", "1.5.4"})
SEMANTIC_CONTRACT_ID = "aquarea_special_status_action_v1"
OPERATION_CONTRACT_ID = "aioaquarea_ng_split_operation_status_v1"
OPERATION_SEMANTIC_CONTRACT_ID = "aquarea_operation_status_action_v1"
COMMAND_STATE_CONTRACT_ID = "aioaquarea_command_state_overlay_v1"
MAX_ZONES = 2
MAX_TIME = 4102444800
ACTIONS = frozenset({"OFF", "IDLE", "HEATING", "COOLING", "HEATING_WATER"})
MODES = {"OFF":"off", "HEAT":"heating", "COOL":"cooling",
         "AUTO_HEAT":"heating", "AUTO_COOL":"cooling"}
REASONS = frozenset({"provider_contract_unverified", "native_source_mapping_unverified",
                    "native_typed_snapshot_unverified", "native_poll_not_current",
                    "native_typed_value_unverified", "native_source_not_current",
                    "native_source_value_conflict", "known_special_status_action_mapping",
                    "provider_semantics_unavailable", "provider_semantics_changed",
                    "known_operation_status_action_mapping", "native_status_not_live",
                    "native_command_state_pending"})

# Python 3.13 changed ast.dump's presentation default to hide empty lists.
# Keep the complete previous canonical form without depending on that default.
_AST_DUMP_OPTIONS = {"show_empty": True} if "show_empty" in inspect.signature(ast.dump).parameters else {}



def valid_semantic_contract(value):
    """Closed capture-time capability proof; release numbers are diagnostic."""
    return (isinstance(value, dict) and set(value) == {"schema", "contract", "verified", "basis", "fingerprint"}
            and type(value.get("schema")) is int and value["schema"] == 1
            and value.get("contract") in (SEMANTIC_CONTRACT_ID, OPERATION_SEMANTIC_CONTRACT_ID) and value.get("verified") is True
            and value.get("basis") == "loaded_source" and isinstance(value.get("fingerprint"), str)
            and re.fullmatch(r"[0-9a-f]{64}", value["fingerprint"]) is not None)


def special_status_contract(raw):
    """Read capture-time semantics; never attach today's proof to old points."""
    if not isinstance(raw, dict):
        return False
    if "compatibility" in raw:
        return (valid_semantic_contract(raw["compatibility"])
                and raw["compatibility"]["contract"] == SEMANTIC_CONTRACT_ID)
    provider = raw.get("provider") if isinstance(raw.get("provider"), dict) else {}
    version = provider.get("integration_version")
    return (provider.get("integration_domain") == "aquarea" and isinstance(version, str)
            and version in _LEGACY_SPECIAL_STATUS_VERSIONS
            and provider.get("library_distribution") == "aioaquarea-ng" and provider.get("library_version") == "1.3.1")


def operation_status_contract(raw):
    """The split status mapping is a separate, capture-time capability."""
    return (isinstance(raw, dict) and valid_semantic_contract(raw.get("compatibility"))
            and raw["compatibility"]["contract"] == OPERATION_SEMANTIC_CONTRACT_ID)


def known_source_contract(raw):
    """Bind original labels to their original proof; never relabel history."""
    return (isinstance(raw, dict) and (
        raw.get("contract_id") == CONTRACT_ID and raw.get("action_semantics") == "special_status"
        and special_status_contract(raw)
        or raw.get("contract_id") == OPERATION_CONTRACT_ID and raw.get("action_semantics") == "operation_status"
        and operation_status_contract(raw)))


def _constant(value):
    if isinstance(value, CodeType):
        return ("code", _code_signature(value))
    if isinstance(value, tuple):
        return ("tuple", tuple(_constant(item) for item in value))
    if isinstance(value, frozenset):
        return ("frozenset", frozenset(_constant(item) for item in value))
    return type(value).__name__, value


def _code_signature(code):
    """Ignore source locations while retaining actual executable semantics."""
    constants = list(code.co_consts)
    # Dedenting a class method changes indentation inside its docstring. This
    # text is not executable; preserve the code/other constants exactly.
    if constants and isinstance(constants[0], str):
        constants[0] = inspect.cleandoc(constants[0])
    return (code.co_code, tuple(_constant(value) for value in constants), code.co_names,
            code.co_varnames, code.co_freevars, code.co_cellvars, code.co_argcount,
            code.co_posonlyargcount, code.co_kwonlyargcount, code.co_flags & 0xFFF,
            code.co_stacksize, getattr(code, "co_exceptiontable", b""))


def _function_tree(function):
    source = inspect.getsource(function)
    if len(source) > 131072:
        raise ValueError("Native source exceeds inspection bound")
    tree = ast.parse(textwrap.dedent(source))
    node = next((item for item in tree.body if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))), None)
    if node is None or sum(1 for _ in ast.walk(node)) > 8192:
        raise ValueError("Native function is not inspectable")
    compiled = compile(ast.Module(body=[node], type_ignores=[]), "<aquarea-semantic-contract>", "exec", dont_inherit=True)
    code = next((value for value in compiled.co_consts if isinstance(value, CodeType) and value.co_name == node.name), None)
    if code is None or _code_signature(code) != _code_signature(function.__code__):
        raise ValueError("Source does not match loaded native code")
    return node


def _module_function_tree(module, class_name, function_name, function):
    """Read a function in its original module/class compiler context."""
    source = inspect.getsource(module)
    if len(source) > 262144:
        raise ValueError("Native module source exceeds inspection bound")
    tree = ast.parse(source)
    owner = tree
    code = compile(tree, "<aquarea-module-contract>", "exec", dont_inherit=True)
    if class_name is not None:
        owner = next((node for node in tree.body if isinstance(node, ast.ClassDef) and node.name == class_name), None)
        code = next((value for value in code.co_consts if isinstance(value, CodeType) and value.co_name == class_name), None)
    node = next((item for item in getattr(owner, "body", ())
                 if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)) and item.name == function_name), None)
    compiled = next((value for value in getattr(code, "co_consts", ())
                     if isinstance(value, CodeType) and value.co_name == function_name), None)
    if (node is None or compiled is None or sum(1 for _ in ast.walk(node)) > 8192
            or _code_signature(compiled) != _code_signature(function.__code__)):
        raise ValueError("Module source does not match loaded native code")
    return node


def _semantic_dump(node):
    return ast.dump(node, include_attributes=False, **_AST_DUMP_OPTIONS)


def _body(node):
    body = node.body
    if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
        body = body[1:]
    return _semantic_dump(ast.Module(body=body, type_ignores=[]))


def _bound_method(function, arguments, data, critical=()):
    code = getattr(function, "__code__", None)
    if (not isinstance(code, CodeType) or code.co_argcount != len(arguments)
            or code.co_varnames[:len(arguments)] != arguments or code.co_kwonlyargcount
            or code.co_flags & (inspect.CO_VARARGS | inspect.CO_VARKEYWORDS)
            or code.co_freevars or code.co_cellvars
            or getattr(function, "__defaults__", None) or getattr(function, "__kwdefaults__", None)):
        return False
    for name in critical:
        expected = getattr(data, name, None)
        if (expected is None or function.__globals__.get(name) is not expected
                or name in code.co_varnames or name in code.co_freevars or name in code.co_cellvars):
            return False
    return True


def loaded_semantic_identity():
    """Cheap cache key, with no source read or native property execution."""
    identities = []
    for module_name, class_name, names in (
            ("aioaquarea.data", "Device", ("current_action", "operation_status", "status_data_mode", "__build_zones__")),
            ("aioaquarea.device_manager", "DeviceManager", ("get_device_status",)),
            ("aioaquarea.entities", "DeviceImpl", ("current_action", "operation_status", "status_data_mode", "__build_zones__")),
            ("aioaquarea.core", "DeviceImpl", ("current_action", "operation_status", "status_data_mode", "__build_zones__"))):
        module = sys.modules.get(module_name)
        cls = getattr(module, class_name, None)
        identities.extend((id(module), id(cls)))
        for name in names:
            try:
                value = inspect.getattr_static(cls, name)
                function = value.fget if isinstance(value, property) else value
                identities.extend((id(value), id(getattr(function, "__code__", None))))
                namespace = getattr(function, "__globals__", {})
                identities.extend(id(namespace.get(key)) for key in ("DeviceStatus", "OperationStatus", "DeviceAction", "DeviceDirection", "ExtendedOperationMode", "StatusDataMode", "parse_device_status", "merge_zone_infos", "DeviceZone"))
            except (AttributeError, TypeError):
                identities.extend((None, None))
    for module_name, names in (("aioaquarea.device_manager", ("parse_device_status", "_device_operation_status", "_parse_zone_status", "_optional_bool")),
                               ("aioaquarea.data", ("parse_special_status", "merge_zone_infos"))):
        module = sys.modules.get(module_name)
        for name in names:
            function = getattr(module, name, None)
            identities.extend((id(function), id(getattr(function, "__code__", None))))
            namespace = getattr(function, "__globals__", {})
            code = getattr(function, "__code__", None)
            identities.extend((key, id(namespace.get(key))) for key in getattr(code, "co_names", ()))
    for module_name, class_name, names in (
            ("aioaquarea.core", "AquareaClient", ("get_device_status",)),
            ("aioaquarea.command_state", "DeviceCommandState", ("unconfirmed", "observe", "commit", "mark", "assume")),
            ("aioaquarea.entities", "DeviceImpl", ("_state",))):
        module = sys.modules.get(module_name)
        cls = getattr(module, class_name, None)
        identities.extend((id(module), id(cls)))
        for name in names:
            try:
                value = inspect.getattr_static(cls, name)
                function = value.fget if isinstance(value, property) else value
                identities.extend((id(value), id(getattr(function, "__code__", None))))
            except (AttributeError, TypeError):
                identities.extend((None, None))
    state_module = sys.modules.get("aioaquarea.command_state")
    for name in ("command_state", "_read", "_write", "_known", "_same"):
        function = getattr(state_module, name, None)
        identities.extend((id(function), id(getattr(function, "__code__", None))))
    return tuple(identities)


# Canonical executable body fingerprints reviewed from the primary SDK source,
# wpatrik14/aioaquarea@893065a81c014cb9aa1d3350446d61c01bccf3b9,
# rechecked unchanged for these functions at v1.6.0
# (58bdd9bc3662950225fc1afc35ab7d084d5789b8).
# These identify loaded semantics, not a release/version allowlist. Comments,
# docstrings, source locations and annotations do not affect this comparison.
_SPLIT_BODIES = {
    "get_device_status": "2a5e0ff076d2d15b6bef5ba05c97ea998d836c2231eb92c25e10a0d74522a3a4",
    "parse_device_status": "7d4310c34dcde3da2c5ae760d2690c22aa5448cba950b1e6506d94c60eae99fb",
    "_device_operation_status": "e4555d30a2a88032285a940d8215587721b925fbf74001027f2e99bca040f08c",
    "_parse_zone_status": "3a450aa3847100780cdf81000c9bce6914bfa82874e165f8806f13d4884e5305",
    "_optional_bool": "bedbf4ed826b44ba67c38610483e594ad9b0ac5622013829a450ba298bd7e35c",
    "parse_special_status": "1f8ac584aba5a6b38671513704c00e4d018586768e3ecd93e99ab2ed48e96668",
    "__build_zones__": "ed21eaa402941b46e66ddb52633957476cdfe8465528f7296c8a3039cc6caab2",
    "merge_zone_infos": "bceb3af7dea006c4f90f79a815f83caf5d0ba69cb7a8d53b21e4f9ac99352b3d",
    "status_data_mode": "ffb13aaba3d93e416fc231d204ecfaf735ac30c2c5876b193b190f6f1228396f",
}

_COMMAND_STATE_BODIES = {
    "get_device_status": "fa18704c2d1d3c49c7406097a3049f18996a703b9843299d260542e0d895e118",
    "unconfirmed": "b8d13634b8fc72f6337494d6d085833d696f9d7319e0eb50e7445056b3bb898f",
    "observe": "9e9386ad66cabb880969ea537678f21e26b9d215104f9b404dd30eb60e6970ec",
    "commit": "b995dfdd9f1417fd3b8641dd683841f354efab240caf3b54fd6449413b91a7eb",
    "mark": "45be2468b11ab68e4ccef02b51d7b6d34f750053ca427ff9f8c84b095d3b4ee1",
    "assume": "860dbe7ca5d4a72e492c7a4dc8be06af882c42a92d4d116204a55f7ab29c358c",
    "_state": "ff092a81ee238890f2ce0e56ab6e84841025dc4331f603b4c0c71e830993dce5",
    "command_state": "b46d6910dca8346165e92cfbc8ade4daad471da3b40450d6e963008801be7a67",
    "_read": "525bed79cb67f622f1321ee8d8c4c1d730b8c80411756ac414467ae48b849e98",
    "_write": "b99222d8199f7701a81f39c80163cc05ee3454a66e68c11abf308db0b9ad98cc",
    "_known": "9845469b8d4835dc28cdca2e66b34f013b4ef933c781dc3f86a540fa017e2ad0",
    "_same": "3cafd952e8b6b9a9363724e8762d2e68d23596f8f2c027f52673853991e6a981",
}


def _command_state_semantics(implementation):
    """Recognise the exact command-overlay capability, not a version label."""
    state_module = sys.modules.get("aioaquarea.command_state")
    if state_module is None:
        try:
            return None if isinstance(inspect.getattr_static(implementation, "_state"), property) else []
        except (AttributeError, TypeError):
            return []
    core = sys.modules.get("aioaquarea.core")
    state_class = getattr(state_module, "DeviceCommandState", None)
    client_class = getattr(core, "AquareaClient", None)
    if (not isinstance(state_class, type) or state_class.__module__ != "aioaquarea.command_state"
            or not isinstance(client_class, type) or client_class.__module__ != "aioaquarea.core"
            or type(getattr(state_module, "COMMAND_STATE_TTL", None)) is not float
            or state_module.COMMAND_STATE_TTL != 60.0):
        return None
    state_property = inspect.getattr_static(implementation, "_state")
    if not isinstance(state_property, property):
        return None
    decorated_client_function = client_class.get_device_status
    client_function = inspect.unwrap(decorated_client_function)
    if (client_function is decorated_client_function
            or getattr(decorated_client_function, "__wrapped__", None) is not client_function):
        return None
    entities = sys.modules.get("aioaquarea.entities")
    functions = (
        (core, "AquareaClient", client_function, ("self", "device_info")),
        (state_module, "DeviceCommandState", state_class.unconfirmed, ("self", "key")),
        (state_module, "DeviceCommandState", state_class.observe, ("self", "status")),
        (state_module, "DeviceCommandState", state_class.commit, ("self", "key", "value", "statuses")),
        (state_module, "DeviceCommandState", state_class.mark, ("self", "key", "value", "statuses")),
        (state_module, "DeviceCommandState", state_class.assume, ("self", "key", "value", "statuses")),
        (entities, "DeviceImpl", state_property.fget, ("self",)),
        (state_module, None, state_module.command_state, ("client", "device_id")),
        (state_module, None, state_module._read, ("status", "key")),
        (state_module, None, state_module._write, ("status", "key", "value")),
        (state_module, None, state_module._known, ("statuses", "key")),
        (state_module, None, state_module._same, ("key", "first", "second")),
    )
    fingerprints = []
    for module, class_name, function, arguments in functions:
        code = getattr(function, "__code__", None)
        if (not isinstance(code, CodeType) or code.co_argcount != len(arguments)
                or code.co_varnames[:len(arguments)] != arguments or code.co_kwonlyargcount
                or code.co_flags & (inspect.CO_VARARGS | inspect.CO_VARKEYWORDS)
                or code.co_freevars or getattr(function, "__defaults__", None)
                or getattr(function, "__kwdefaults__", None)):
            return None
        fingerprint = hashlib.sha256(_body(_module_function_tree(
            module, class_name, function.__name__, function)).encode()).hexdigest()
        if fingerprint != _COMMAND_STATE_BODIES.get(function.__name__):
            return None
        fingerprints.append(fingerprint)
    if (client_function.__globals__.get("command_state") is not state_module.command_state
            or state_property.fget.__globals__.get("command_state") is not state_module.command_state):
        return None
    for name, expected in (("_Pending", ("target", "stale", "expires")),
                           ("_Unconfirmed", ("target", "before", "expires"))):
        cls = getattr(state_module, name, None)
        if (not isinstance(cls, type) or cls.__module__ != "aioaquarea.command_state"
                or tuple(getattr(cls, "__dataclass_fields__", {})) != expected):
            return None
    bindings = {
        state_class.observe: ("_read", "_same", "_write"),
        state_class.commit: ("_known", "_same", "_write", "_Pending"),
        state_class.mark: ("_known", "_same", "_Unconfirmed"),
        state_class.assume: ("_known", "_same", "_write", "_Unconfirmed"),
    }
    for function, names in bindings.items():
        if any(function.__globals__.get(name) is not getattr(state_module, name) for name in names):
            return None
    return fingerprints


def _split_semantics(data, manager, implementation, parser_function):
    """Check the actual manager delegate, helpers, quality and zone rebuild."""
    device = data.Device
    quality = inspect.getattr_static(device, "status_data_mode")
    builder = inspect.getattr_static(device, "__build_zones__")
    if (not isinstance(quality, property)
            or inspect.getattr_static(implementation, "status_data_mode") is not quality
            or inspect.getattr_static(implementation, "__build_zones__") is not builder):
        return None
    status_mode = data.StatusDataMode
    if (set(status_mode.__members__) != {"LIVE", "CACHED"}
            or any(type(status_mode[name].value) is not int or status_mode[name].value != value
                   for name, value in (("LIVE", 0), ("CACHED", 1)))):
        return None
    functions = (
        (parser_function, ("self", "device_info"), (), {"parse_device_status": manager.parse_device_status, "StatusDataMode": status_mode}),
        (manager.parse_device_status, ("long_id", "json_response", "data_mode"), (status_mode.LIVE,),
         {**{name: getattr(data, name) for name in ("DeviceStatus", "DeviceModeStatus", "ExtendedOperationMode", "FaultError", "DeviceDirection", "PumpDuty", "TankStatus", "OperationStatus", "QuietMode", "ForceDHW", "ForceHeater", "HolidayTimer", "PowerfulTime", "StatusDataMode", "parse_special_status")},
          **{name: getattr(manager, name) for name in ("_device_operation_status", "_parse_zone_status", "_optional_bool")}}),
        (manager._device_operation_status, ("device", "zones", "tank"), (), {"OperationStatus": data.OperationStatus}),
        (manager._parse_zone_status, ("zone_status",), (), {"OperationStatus": data.OperationStatus, "DeviceZoneStatus": data.DeviceZoneStatus}),
        (manager._optional_bool, ("value",), (), {}),
        (data.parse_special_status, ("value",), (), {"SpecialStatus": data.SpecialStatus}),
        (builder, ("self", "zones_info"), (), {"merge_zone_infos": data.merge_zone_infos, "DeviceZone": data.DeviceZone}),
        (data.merge_zone_infos, ("info_zones", "status"), (), {name: getattr(data, name) for name in ("DeviceZoneInfo", "ZoneSensor", "ZoneType", "SensorMode", "ZONE_SENSOR_IDS")}),
        (quality.fget, ("self",), (), {}),
    )
    fingerprints = []
    for function, arguments, defaults, bindings in functions:
        code = getattr(function, "__code__", None)
        if (not isinstance(code, CodeType) or code.co_argcount != len(arguments)
                or code.co_varnames[:len(arguments)] != arguments or code.co_kwonlyargcount
                or code.co_flags & (inspect.CO_VARARGS | inspect.CO_VARKEYWORDS) or code.co_freevars
                or (getattr(function, "__defaults__", None) or ()) != defaults
                or getattr(function, "__kwdefaults__", None)
                or any(function.__globals__.get(name) is not value for name, value in bindings.items())):
            return None
        tree = _function_tree(function)
        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load) and hasattr(builtins, node.id):
                if function.__globals__.get(node.id, getattr(builtins, node.id)) is not getattr(builtins, node.id):
                    return None
        fingerprint = hashlib.sha256(_body(tree).encode()).hexdigest()
        if fingerprint != _SPLIT_BODIES.get(function.__name__):
            return None
        fingerprints.append(fingerprint)
    return fingerprints


def _returned_status_calls(parser):
    """Every return must directly follow its own actual typed construction."""
    if any(isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda))
           for node in ast.walk(parser) if node is not parser):
        return None
    returns, calls = [], []
    def visit(node):
        for _name, value in ast.iter_fields(node):
            if isinstance(value, list):
                for index, child in enumerate(value):
                    if isinstance(child, ast.Return):
                        previous = value[index-1] if index else None
                        if (not isinstance(previous, ast.Assign) or len(previous.targets) != 1
                                or not isinstance(previous.targets[0], ast.Name) or not isinstance(child.value, ast.Name)
                                or previous.targets[0].id != child.value.id or not isinstance(previous.value, ast.Call)
                                or not isinstance(previous.value.func, ast.Name) or previous.value.func.id != "DeviceStatus"):
                            raise ValueError("Returned status is not the inspected construction")
                        returns.append(child)
                        calls.append(previous.value)
                    if isinstance(child, ast.AST):
                        visit(child)
            elif isinstance(value, ast.AST):
                visit(value)
    visit(parser)
    constructors = [node for node in ast.walk(parser) if isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Name) and node.func.id == "DeviceStatus"]
    if not returns or {id(node) for node in constructors} != {id(node) for node in calls}:
        return None
    # Keep the mapping bound to the actual unmodified response status dict.
    device_assignments = [node for node in ast.walk(parser) if isinstance(node, ast.Assign)
                          and any(isinstance(target, ast.Name) and target.id == "device" for target in node.targets)]
    expected_device = _semantic_dump(ast.parse('json_response.get("status")', mode="eval").body)
    if (len(device_assignments) != 1 or len(device_assignments[0].targets) != 1
            or _semantic_dump(device_assignments[0].value) != expected_device):
        return None
    approved_target = device_assignments[0].targets[0]
    parents = {id(child): parent for parent in ast.walk(parser) for child in ast.iter_child_nodes(parent)}
    for node in ast.walk(parser):
        if isinstance(node, ast.Name) and node.id == "device":
            if isinstance(node.ctx, (ast.Store, ast.Del)) and node is not approved_target:
                return None
            if isinstance(node.ctx, ast.Load):
                parent = parents.get(id(node))
                call = parents.get(id(parent)) if parent is not None else None
                if (not isinstance(parent, ast.Attribute) or parent.value is not node or parent.attr != "get"
                        or not isinstance(call, ast.Call) or call.func is not parent):
                    return None
        if isinstance(node, ast.ExceptHandler) and node.name == "device":
            return None
        if isinstance(node, (ast.Global, ast.Nonlocal)) and "device" in node.names:
            return None
    for node in ast.walk(parser):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
            if node.func.value.id == "device" and node.func.attr != "get":
                return None
        if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.Delete)):
            targets = node.targets if isinstance(node, (ast.Assign, ast.Delete)) else [node.target]
            for target in targets:
                if isinstance(target, (ast.Subscript, ast.Attribute)) and isinstance(target.value, ast.Name) and target.value.id == "device":
                    return None
    return calls


def inspect_loaded_aquarea_semantics():
    """Inspect loaded code off-loop; never call a provider function or network.

    Release numbers, comments and formatting do not establish authority. The
    parser's real returned status, raw field and inherited action must retain
    their meaning. Unrecognised implementations stay unknown for source review.
    """
    unknown = {"compatibility": None, "compatibility_state": "unknown",
               "reason_code": "provider_semantics_unavailable", "compatibility_detail": "loaded_semantics_not_inspectable"}
    try:
        data = sys.modules.get("aioaquarea.data")
        manager = sys.modules.get("aioaquarea.device_manager")
        entities = sys.modules.get("aioaquarea.entities") or sys.modules.get("aioaquarea.core")
        device, implementation = getattr(data, "Device", None), getattr(entities, "DeviceImpl", None)
        action = inspect.getattr_static(device, "current_action")
        operation = inspect.getattr_static(device, "operation_status")
        parser_function = getattr(getattr(manager, "DeviceManager", None), "get_device_status")
        if (not isinstance(action, property) or not isinstance(operation, property)
                or inspect.getattr_static(implementation, "current_action") is not action
                or inspect.getattr_static(implementation, "operation_status") is not operation
                or not _bound_method(action.fget, ("self",), data, ("DeviceAction", "DeviceDirection", "ExtendedOperationMode", "OperationStatus"))
                or not _bound_method(operation.fget, ("self",), data)):
            return unknown
        split = "parse_device_status" in getattr(getattr(parser_function, "__code__", None), "co_names", ())
        split_fingerprints = _split_semantics(data, manager, implementation, parser_function) if split else None
        if split and not split_fingerprints:
            return {**unknown, "compatibility_state": "incompatible", "reason_code": "provider_semantics_changed",
                    "compatibility_detail": "split_status_or_quality_mapping_changed"}
        command_fingerprints = _command_state_semantics(implementation)
        if command_fingerprints is None:
            return {**unknown, "compatibility_state": "incompatible", "reason_code": "provider_semantics_changed",
                    "compatibility_detail": "command_state_overlay_semantics_changed"}
        parser = _function_tree(parser_function)
        calls = [] if split else _returned_status_calls(parser)
        if not split and (not _bound_method(parser_function, ("self", "device_info"), data, ("DeviceStatus", "OperationStatus")) or not calls):
            return unknown
        fields = [next((field.value for field in call.keywords if field.arg == "operation_status"), None) for call in calls]
        expected_field = _semantic_dump(ast.parse('OperationStatus(device.get("specialStatus"))', mode="eval").body)
        field_dumps = [_semantic_dump(field) if field is not None else None for field in fields]
        if any(value != expected_field for value in field_dumps):
            global_field = _semantic_dump(ast.parse('OperationStatus(device.get("operationStatus"))', mode="eval").body)
            if any(value == global_field for value in field_dumps):
                return {**unknown, "compatibility_state": "incompatible", "reason_code": "provider_semantics_changed",
                        "compatibility_detail": "operation_status_no_longer_special_status"}
            return {**unknown, "compatibility_state": "incompatible", "reason_code": "provider_semantics_changed",
                    "compatibility_detail": "operation_status_mapping_changed"}
        action_tree, operation_tree = _function_tree(action.fget), _function_tree(operation.fget)
        expected_action = ast.parse('''def current_action(self):
    if self.operation_status == OperationStatus.OFF:
        return DeviceAction.OFF
    direction = self.current_direction
    if direction == DeviceDirection.IDLE:
        return DeviceAction.IDLE
    if self.has_tank and direction == DeviceDirection.WATER and self.tank.operation_status == OperationStatus.ON:
        return DeviceAction.HEATING_WATER
    mode = self.mode
    if direction == DeviceDirection.PUMP and mode != ExtendedOperationMode.OFF:
        return DeviceAction.HEATING if mode in (ExtendedOperationMode.HEAT, ExtendedOperationMode.AUTO_HEAT) else DeviceAction.COOLING
    return DeviceAction.IDLE
''').body[0]
        expected_operation = ast.parse('def operation_status(self):\n    return self._status.operation_status').body[0]
        if _body(action_tree) != _body(expected_action) or _body(operation_tree) != _body(expected_operation):
            return {**unknown, "compatibility_state": "incompatible", "reason_code": "provider_semantics_changed",
                    "compatibility_detail": "action_or_status_getter_semantics_changed"}
        fingerprint = hashlib.sha256((_semantic_dump(parser) + _body(action_tree) + _body(operation_tree)
                                      + "".join(split_fingerprints or [])
                                      + "".join(command_fingerprints or [])).encode()).hexdigest()
        proof = {"schema": 1, "contract": OPERATION_SEMANTIC_CONTRACT_ID if split else SEMANTIC_CONTRACT_ID, "verified": True,
                 "basis": "loaded_source", "fingerprint": fingerprint}
        return {"compatibility": proof, "compatibility_state": "compatible",
                "reason_code": "known_operation_status_action_mapping" if split else "known_special_status_action_mapping",
                "compatibility_detail": "loaded_split_operation_status_action_semantics" if split else "loaded_special_status_action_semantics",
                "command_state_contract": COMMAND_STATE_CONTRACT_ID if command_fingerprints else None,
                "_loaded_device_class": implementation}
    except (AttributeError, TypeError, ValueError, OSError, SyntaxError, RuntimeError):
        return unknown


def _number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    try:
        value = float(value)
        return value if math.isfinite(value) else None
    except (ValueError, TypeError, OverflowError):
        return None


def _time(value):
    value = _number(value)
    return value if value is not None and 0 < value <= MAX_TIME else None


def _enum(value, allowed, default=None):
    return value if isinstance(value, str) and value in allowed else default


def _version(value):
    return value if isinstance(value, str) and re.fullmatch(r"\d{1,4}\.\d{1,4}\.\d{1,4}(?:[-+][A-Za-z0-9.]{1,16})?", value) else None


def _dict(value):
    return value if isinstance(value, dict) else {}


def _project(raw, captured_at, stale_s, *, retained=False):
    if not isinstance(raw, dict):
        return None
    now = _time(captured_at)
    outer_stale, source_stale = _number(stale_s), _number(raw.get("stale_s"))
    stale = (min(outer_stale, source_stale) if outer_stale is not None and source_stale is not None
             and 0 < outer_stale <= 600 and 0 < source_stale <= 600 else None)
    def fresh(value):
        return bool(now is not None and value is not None and stale is not None and -5 <= now-value <= stale)
    def observed(row):
        stamp, native = _time(row.get("observed_at")), _time(row.get("native_observed_at"))
        return {"observed_at":stamp, "fresh":fresh(stamp),
                "native_observed_at":native, "native_fresh":fresh(native)}

    provider_raw = _dict(raw.get("provider"))
    provider = {"integration_domain":_enum(provider_raw.get("integration_domain"), AQUAREA_INTEGRATION_DOMAINS),
                "integration_version":_version(provider_raw.get("integration_version")),
                "library_distribution":_enum(provider_raw.get("library_distribution"), {"aioaquarea-ng"}),
                "library_version":_version(provider_raw.get("library_version"))}
    provider_loaded = raw.get("provider_loaded") is True
    known = (type(raw.get("schema")) is int and raw["schema"] == 1 and raw.get("read_only") is True and provider_loaded
             and provider["integration_domain"] in AQUAREA_INTEGRATION_DOMAINS and known_source_contract(raw))
    split = known and raw.get("contract_id") == OPERATION_CONTRACT_ID
    pump_raw, direction_raw, program_raw, tank_raw = (_dict(raw.get(key)) for key in ("pump","direction","program","tank"))
    pump = {"state":_enum(pump_raw.get("state"), {"on","off"}, "unknown"), **observed(pump_raw)}
    direction = {"state":_enum(direction_raw.get("state"), {"IDLE","PUMP","WATER"}), **observed(direction_raw)}
    mode = _enum(program_raw.get("raw_mode"), MODES)
    program = {"state":_enum(program_raw.get("state"), {"heating","cooling","off"}),
               "raw_mode":mode, **observed(program_raw)}
    tank = {"enabled":tank_raw.get("enabled") if type(tank_raw.get("enabled")) is bool else None, **observed(tank_raw)}
    zones_raw = raw.get("zones")
    zones = []
    valid_zones = isinstance(zones_raw, list) and 1 <= len(zones_raw) <= MAX_ZONES and all(isinstance(row,dict) for row in zones_raw)
    if isinstance(zones_raw, list):
        for index, value in enumerate(zones_raw[:MAX_ZONES], 1):
            row = _dict(value)
            zones.append({"number":index,
                          "enabled":row.get("enabled") if type(row.get("enabled")) is bool else None,
                          "state":_enum(row.get("state"), {"heat","cool","auto","off"}), **observed(row)})
    original = _time(raw.get("observed_at"))
    registered = raw.get("native_device_registered") is True
    claimed = raw.get("verified") is True if retained else raw.get("status") == "verified"
    valid_optional = lambda row: (row.get("native_observed_at") is None or _time(row.get("native_observed_at")) is not None)
    typed_rows = (tank_raw.get("enabled") is None or type(tank_raw.get("enabled")) is bool)
    if valid_zones:
        typed_rows = typed_rows and all((row.get("enabled") is None or type(row.get("enabled")) is bool)
                                      and (row.get("state") is None or _enum(row.get("state"), {"heat","cool","auto","off"}) is not None)
                                      for row in zones_raw)
    all_rows = [pump_raw,direction_raw,program_raw,tank_raw,*zones_raw] if valid_zones else []
    verified = bool(known and claimed and provider_loaded and registered and fresh(original)
                    and (not split or raw.get("status_data_mode") == "LIVE"
                         and raw.get("device_operation_status") in ("ON", "OFF", "UNKNOWN"))
                    and pump["state"] != "unknown" and direction["state"] is not None and program["state"] is not None
                    and mode is not None and MODES[mode] == program["state"] and valid_zones and typed_rows
                    and all(valid_optional(row) for row in all_rows)
                    and all(row["fresh"] for row in (pump,direction,program,tank,*zones)))
    result = {"schema":1, "read_only":True, "provider":provider,
            "contract_id":raw["contract_id"] if known else None, "action_semantics":raw["action_semantics"] if known else "unknown",
            "verified":verified, "provider_loaded":provider_loaded, "native_device_registered":registered,
            "observed_at":original, "stale_s":stale, "fresh":fresh(original),
            "raw_device_action":_enum(raw.get("raw_device_action"), ACTIONS),
            "reason_code":_enum(raw.get("reason_code"), REASONS, "provider_contract_unverified"),
            "pump":pump, "direction":direction, "program":program, "tank":tank, "zones":zones}
    if "compatibility" in raw:
        result["compatibility"] = dict(raw["compatibility"]) if valid_semantic_contract(raw["compatibility"]) else None
    if split:
        result["device_operation_status"] = _enum(raw.get("device_operation_status"), {"ON", "OFF", "UNKNOWN"})
        result["status_data_mode"] = _enum(raw.get("status_data_mode"), {"LIVE", "CACHED"})
    return result


def contract_evidence(raw, captured_at, stale_s):
    """Project one current contract; absent legacy metadata remains absent."""
    return _project(raw, captured_at, stale_s)


def retained_contract_evidence(raw, captured_at, stale_s):
    """Validate closed stored fields and freshness at their original capture.

    No contemporary device, mapping or timestamp is read. Unknown contracts
    cannot be promoted by optimistic booleans, a new library version, private
    strings or a stale source marked fresh. Additional keys are rejected.
    """
    if raw is None:
        return None
    if not isinstance(raw, dict):
        raise ValueError("Ongeldig historisch broncontract")
    clean = _project(raw, captured_at, stale_s, retained=True)
    if clean != raw:
        raise ValueError("Tegenstrijdig historisch broncontract")
    # Equality treats 1 as True in Python; require actual booleans and schema
    # types separately before accepting persisted flags.
    if (type(raw.get("schema")) is not int or raw["schema"] != 1 or raw.get("read_only") is not True
            or any(type(raw.get(key)) is not bool for key in ("verified","provider_loaded","native_device_registered","fresh"))):
        raise ValueError("Ongeldig historisch broncontract")
    for row in [raw["pump"],raw["direction"],raw["program"],raw["tank"],*raw["zones"]]:
        if any(type(row.get(key)) is not bool for key in ("fresh","native_fresh")):
            raise ValueError("Ongeldig historisch broncontract")
        if "enabled" in row and row["enabled"] is not None and type(row["enabled"]) is not bool:
            raise ValueError("Ongeldig historisch broncontract")
    if any(type(row.get("number")) is not int for row in raw["zones"]):
        raise ValueError("Ongeldig historisch broncontract")
    return clean

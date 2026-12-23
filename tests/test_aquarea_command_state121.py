"""Probe the pinned published SDK wheel without importing it into HA fixtures."""
from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys

from custom_components.solar_pilot.operation_source_evidence import COMMAND_STATE_CONTRACT_ID


def test_pinned_aioaquarea_170_wheel_has_the_reviewed_command_overlay_contract():
    source = Path("custom_components/solar_pilot/operation_source_evidence.py").resolve()
    script = f'''import importlib.util, json, sys, types
package = types.ModuleType("isolated_probe")
package.__path__ = []
sys.modules["isolated_probe"] = package
constants = types.ModuleType("isolated_probe.const")
constants.AQUAREA_INTEGRATION_DOMAINS = frozenset(("aquarea", "aquarea_smart_cloud"))
sys.modules["isolated_probe.const"] = constants
import aioaquarea.data, aioaquarea.device_manager, aioaquarea.entities
import aioaquarea.core, aioaquarea.command_state
spec = importlib.util.spec_from_file_location("isolated_probe.operation_source_evidence", {str(source)!r})
module = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = module
spec.loader.exec_module(module)
result = module.inspect_loaded_aquarea_semantics()
result.pop("_loaded_device_class", None)
print(json.dumps(result, sort_keys=True))
'''
    result = json.loads(subprocess.check_output([sys.executable, "-c", script], text=True))
    assert result["compatibility_state"] == "compatible"
    assert result["command_state_contract"] == COMMAND_STATE_CONTRACT_ID
    assert result["compatibility"]["contract"] == "aquarea_operation_status_action_v1"
    assert result["reason_code"] == "known_operation_status_action_mapping"

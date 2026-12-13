import httpx
import pytest
from pydantic_ai import Agent
from pydantic_ai.agent.spec import AgentSpec, CapabilityNamespace, CapabilitySpec
from pydantic_ai.workspaces import WorkspaceRef
from pydantic_ai_harness.e2b_sandbox import E2BSandboxBackend

from pydantic_ai_bead import BeadSandbox


def test_missing_key_does_not_use_e2b_key(monkeypatch):
    monkeypatch.delenv("BEAD_API_KEY", raising=False)
    monkeypatch.setenv("E2B_API_KEY", "unrelated-key")
    with pytest.raises(RuntimeError, match="BEAD_API_KEY"):
        BeadSandbox()


@pytest.mark.anyio
@pytest.mark.parametrize("anyio_backend", ["asyncio"])
async def test_agent_spec_loads_registered_capability(monkeypatch, anyio_backend):
    monkeypatch.setenv("BEAD_API_KEY", "test-bead-key")
    spec = AgentSpec(model="test", capabilities=[CapabilitySpec(name="BeadSandbox", arguments={"sandbox_timeout": 120})])
    agent = Agent.from_spec(spec, capability_namespace=CapabilityNamespace(entry_points="pydantic_ai.capabilities"))
    async with agent.iter("Inspect the configured workspace") as run:
        assert isinstance(run.ctx.deps.workspace.backend, E2BSandboxBackend)


@pytest.mark.anyio
@pytest.mark.parametrize("anyio_backend", ["asyncio"])
async def test_destroy_sends_delete_to_bead_with_bead_key(monkeypatch, anyio_backend):
    monkeypatch.setenv("BEAD_API_KEY", "test-bead-key")
    monkeypatch.setenv("E2B_API_KEY", "other-key")
    monkeypatch.setenv("E2B_API_URL", "https://example.invalid")
    monkeypatch.setenv("E2B_DOMAIN", "example.invalid")
    monkeypatch.setenv("E2B_DEBUG", "true")

    async def respond(_client, request, **_kwargs):
        assert request.method == "DELETE"
        assert str(request.url) == "https://api.bead.run/sandboxes/example-id"
        assert request.headers["X-API-Key"] == "test-bead-key"
        return httpx.Response(204, request=request)

    monkeypatch.setattr(httpx.AsyncClient, "send", respond)
    await BeadSandbox().destroy(WorkspaceRef(provider="e2b", id="example-id"))

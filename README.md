# pydantic-ai-bead

Run a Pydantic AI agent's commands and file operations in a bead sandbox. The
capability uses Pydantic AI Harness's E2B workspace backend.

## Install

~~~sh
pip install pydantic-ai-bead
~~~

Set **BEAD_API_KEY** to your [bead organization key](https://docs.bead.run/).
For this example, also install the OpenAI extra with
`pip install 'pydantic-ai-slim[openai]'` and set **OPENAI_API_KEY**.

## Run a command in a sandbox

~~~python
import asyncio

from pydantic_ai import Agent, RunContext
from pydantic_ai.capabilities import Hooks
from pydantic_ai_harness.shell import Shell

from pydantic_ai_bead import BeadSandbox


async def main():
    sandbox = BeadSandbox(sandbox_timeout=300)
    hooks = Hooks()

    @hooks.on.run_error
    async def cleanup_failed_run(ctx: RunContext[None], *, error: BaseException):
        if ctx.workspace.ref is not None:
            await sandbox.destroy(ctx.workspace.ref)
        raise error

    agent = Agent("openai:gpt-5-mini", capabilities=[sandbox, Shell(), hooks])
    result = await agent.run("Run python --version in the sandbox and report it.")
    try:
        print(result.output)
    finally:
        if result.workspace.ref is not None:
            await sandbox.destroy(result.workspace.ref)


asyncio.run(main())
~~~

Add `FileSystem()` from `pydantic_ai_harness.file_system` for file tools.
To reuse a sandbox across runs, save `result.workspace.ref` and pass it as
`workspace=ref` to a later run. Call `await sandbox.destroy(ref)` when
finished. Workspaces pause at their deadline and can retain billable storage
until deleted.

For agent specs, register the `pydantic_ai.capabilities` entry point group
with `CapabilityNamespace(entry_points="pydantic_ai.capabilities")` and
reference `BeadSandbox` by name. The key comes from the process environment.

[Apache-2.0](LICENSE)

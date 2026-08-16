"""Random tips shown at CLI session start to help users discover features."""

import random

from agent.i18n import get_language


# ---------------------------------------------------------------------------
# Tip corpus — one-liners covering slash commands, CLI flags, config,
# keybindings, tools, gateway, skills, profiles, and workflow tricks.
# ---------------------------------------------------------------------------

TIPS = [
    # --- Slash Commands ---
    "/background <prompt> (alias /bg or /btw) runs a task in a separate session while your current one stays free.",
    "/branch forks the current session so you can explore a different direction without losing progress.",
    "/compress manually compresses conversation context when things get long.",
    "/rollback lists filesystem checkpoints — restore files the agent modified to any prior state.",
    "/rollback diff 2 previews what changed since checkpoint 2 without restoring anything.",
    "/rollback 2 src/file.py restores a single file from a specific checkpoint.",
    "/title \"my project\" names your session — resume it later with /resume or hermes -c.",
    "/resume picks up where you left off in a previously named session.",
    "/queue <prompt> queues a message for the next turn without interrupting the current one.",
    "/undo removes the last user/assistant exchange from the conversation.",
    "/retry resends your last message — useful when the agent's response wasn't quite right.",
    "/verbose cycles tool progress display: off → new → all → verbose.",
    "/reasoning high increases the model's thinking depth. /reasoning show displays the reasoning.",
    "/fast toggles priority processing for faster API responses (provider-dependent).",
    "/yolo skips all dangerous command approval prompts for the rest of the session.",
    "/model lets you switch models mid-session — try /model sonnet or /model gpt-5.",
    "/model --global changes your default model permanently.",
    "/personality pirate sets a fun personality — 14 built-in options from kawaii to shakespeare.",
    "/skin changes the CLI theme — try ares, mono, slate, poseidon, or charizard.",
    "/statusbar toggles a persistent bar showing model, tokens, context fill %, cost, and duration.",
    "/tools disable browser temporarily removes browser tools for the current session.",
    "/browser connect attaches browser tools to your running Chromium-family browser via CDP.",
    "/plugins lists installed plugins and their status.",
    "/cron manages scheduled tasks — set up recurring prompts with delivery to any platform.",
    "/reload-mcp hot-reloads MCP server configuration without restarting.",
    "/usage shows token usage, cost breakdown, and session duration.",
    "/insights shows usage analytics for the last 30 days.",
    "/paste checks your clipboard for an image and attaches it to your next message.",
    "/profile shows which profile is active and its home directory.",
    "/config shows your current configuration at a glance.",
    "/stop kills all running background processes spawned by the agent.",

    # --- @ Context References ---
    "@file:path/to/file.py injects file contents directly into your message.",
    "@file:main.py:10-50 injects only lines 10-50 of a file.",
    "@folder:src/ injects a directory tree listing.",
    "@diff injects your unstaged git changes into the message.",
    "@staged injects your staged git changes (git diff --staged).",
    "@git:5 injects the last 5 commits with full patches.",
    "@url:https://example.com fetches and injects a web page's content.",
    "Typing @ triggers filesystem path completion — navigate to any file interactively.",
    "Combine multiple references: \"Review @file:main.py and @file:test.py for consistency.\"",

    # --- Keybindings ---
    "Alt+Enter inserts a newline for multi-line input. (Windows Terminal intercepts Alt+Enter — use Ctrl+Enter instead.)",
    "Ctrl+C interrupts the agent. Double-press within 2 seconds to force exit.",
    "Ctrl+Z suspends Hermes to the background — run fg in your shell to resume.",
    "Tab accepts auto-suggestion ghost text or autocompletes slash commands.",
    "Type a new message while the agent is working to interrupt and redirect it.",
    "Alt+V pastes an image from your clipboard into the conversation.",
    "Pasting 5+ lines auto-saves to a file and inserts a compact reference instead.",

    # --- CLI Flags ---
    "hermes -c resumes your most recent CLI session. hermes -c \"project name\" resumes by title.",
    "hermes -w creates an isolated git worktree — perfect for parallel agent workflows.",
    "hermes -w -q \"Fix issue #42\" combines worktree isolation with a one-shot query.",
    "hermes chat -t web,terminal enables only specific toolsets for a focused session.",
    "hermes chat -s github-pr-workflow preloads a skill at launch.",
    "hermes chat -q \"query\" runs a single non-interactive query and exits.",
    "hermes chat --max-turns 1000 overrides the default 500-iteration limit per turn.",
    "hermes chat --checkpoints enables filesystem snapshots before every destructive file change.",
    "hermes --yolo bypasses all dangerous command approval prompts for the entire session.",
    "hermes chat --source telegram tags the session for filtering in hermes sessions list.",
    "hermes -p work chat runs under a specific profile without changing your default.",

    # --- CLI Subcommands ---
    "hermes doctor --fix diagnoses and auto-repairs config and dependency issues.",
    "hermes dump outputs a compact setup summary — great for bug reports.",
    "hermes config set KEY VALUE auto-routes secrets to .env and everything else to config.yaml.",
    "hermes config edit opens config.yaml in your default editor.",
    "hermes config check scans for missing or stale configuration options.",
    "hermes sessions browse opens an interactive session picker with search.",
    "hermes sessions stats shows session counts by platform and database size.",
    "hermes sessions prune --older-than 30 cleans up old sessions.",
    "hermes skills search react --source skills-sh searches the skills.sh public directory.",
    "hermes skills check scans installed hub skills for upstream updates.",
    "hermes skills tap add myorg/skills-repo adds a custom GitHub skill source.",
    "hermes skills snapshot export setup.json exports your skill configuration for backup or sharing.",
    "hermes mcp add github --command npx adds MCP servers from the command line.",
    "hermes mcp serve runs Hermes itself as an MCP server for other agents.",
    "hermes auth add lets you add multiple API keys for credential pool rotation.",
    "hermes completion bash >> ~/.bashrc enables tab completion for all commands and profiles.",
    "hermes logs -f follows agent.log in real time. --level WARNING --since 1h filters output.",
    "hermes backup creates a zip backup of your entire Hermes home directory.",
    "hermes profile create coder creates an isolated profile that becomes its own command.",
    "hermes profile create work --clone copies your current config and keys to a new profile.",
    "hermes update syncs new bundled skills to ALL profiles automatically.",
    "hermes gateway install sets up Hermes as a system service (systemd/launchd).",
    "hermes memory setup lets you configure an external memory provider (Honcho, Mem0, etc.).",
    "hermes webhook subscribe creates event-driven webhook routes with HMAC validation.",
    "Save money: hermes tools disables unused tools, hermes skills config trims skills down.",
    "/reasoning low or /reasoning minimal cuts thinking depth below the default (medium) — faster, cheaper responses.",
    "hermes models routes vision, compression, and aux tasks to cheaper models — cuts background token cost 85%+ without downgrading your main chat model.",

    # --- Configuration ---
    "Set display.bell_on_complete: true in config.yaml to hear a bell when long tasks finish.",
    "Set display.streaming: true to see tokens appear in real time as the model generates.",
    "Set display.show_reasoning: true to watch the model's chain-of-thought reasoning.",
    "Set display.compact: true to reduce whitespace in output for denser information.",
    "Set display.busy_input_mode: queue to queue messages instead of interrupting the agent, or steer to inject them mid-run via /steer.",
    "Set display.resume_display: minimal to skip the full conversation recap on session resume.",
    "Set compression.threshold: 0.50 to control when auto-compression fires (default: 50% of context).",
    "Set agent.max_turns: 1000 to let the agent take more tool-calling steps per turn.",
    "Set file_read_max_chars: 200000 to increase the max content per read_file call.",
    "Set approvals.mode: smart to let an LLM auto-approve safe commands and auto-deny dangerous ones.",
    "Set fallback_model in config.yaml to automatically fail over to a backup provider.",
    "Set privacy.redact_pii: true to hash user IDs and phone numbers before sending to the LLM.",
    "Set browser.record_sessions: true to auto-record browser sessions as WebM videos.",
    "Set worktree: true in config.yaml to always create a git worktree (same as hermes -w).",
    "Set security.website_blocklist.enabled: true to block specific domains from web tools.",
    "Set cron.wrap_response: false to deliver raw agent output without the cron header/footer.",
    "HERMES_TIMEZONE overrides the server timezone with any IANA timezone string.",
    "Environment variable substitution works in config.yaml: use ${VAR_NAME} syntax.",
    "Quick commands in config.yaml run shell commands instantly with zero token usage.",
    "Custom personalities can be defined in config.yaml under agent.personalities.",
    "provider_routing controls OpenRouter provider sorting, whitelisting, and blacklisting.",

    # --- Tools & Capabilities ---
    "execute_code runs Python scripts that call Hermes tools programmatically — results stay out of context.",
    "delegate_task spawns up to 3 concurrent sub-agents by default (delegation.max_concurrent_children) with isolated contexts for parallel work.",
    "web_extract works on PDF URLs — pass any PDF link and it converts to markdown.",
    "search_files is ripgrep-backed and faster than grep — use it instead of terminal grep.",
    "patch uses 9 fuzzy matching strategies so minor whitespace differences won't break edits.",
    "patch supports V4A format for bulk multi-file edits in a single call.",
    "read_file suggests similar filenames when a file isn't found.",
    "read_file auto-deduplicates — re-reading an unchanged file returns a lightweight stub.",
    "browser_vision takes a screenshot and analyzes it with AI — works for CAPTCHAs and visual content.",
    "browser_console can evaluate JavaScript expressions in the page context.",
    "image_generate creates images with FLUX 2 Pro and automatic 2x upscaling.",
    "text_to_speech converts text to audio — plays as voice bubbles on Telegram.",
    "send_message can reach any connected messaging platform from within a session.",
    "The todo tool helps the agent track complex multi-step tasks during a session.",
    "session_search performs full-text search across ALL past conversations.",
    "The agent automatically saves preferences, corrections, and environment facts to memory.",
    "/moa routes one hard prompt through your configured Mixture of Agents model set.",
    "Terminal commands support background mode with notify_on_complete for long-running tasks.",
    "Terminal background processes support watch_patterns to alert on specific output lines.",
    "The terminal tool supports 6 backends: local, Docker, SSH, Modal, Daytona, and Singularity.",

    # --- Profiles ---
    "Each profile gets its own config, API keys, memory, sessions, skills, and cron jobs.",
    "Profile names become shell commands — 'hermes profile create coder' creates the 'coder' command.",
    "hermes profile export coder -o backup.tar.gz creates a portable profile archive.",
    "If two profiles accidentally share a bot token, the second gateway is blocked with a clear error.",

    # --- Sessions ---
    "Sessions auto-generate descriptive titles after the first exchange — no manual naming needed.",
    "Session titles support lineage: \"my project\" → \"my project #2\" → \"my project #3\".",
    "When exiting, Hermes prints a resume command with session ID and stats.",
    "hermes sessions export backup.jsonl exports all sessions for backup or analysis.",
    "hermes -r SESSION_ID resumes any specific past session by its ID.",

    # --- Memory ---
    "Memory is a frozen snapshot — changes appear in the system prompt only at next session start.",
    "Memory entries are automatically scanned for prompt injection and exfiltration patterns.",
    "The agent has two memory stores: personal notes (~2200 chars) and user profile (~1375 chars).",
    "Corrections you give the agent (\"no, do it this way\") are often auto-saved to memory.",

    # --- Skills ---
    "Over 80 bundled skills covering github, creative, mlops, productivity, research, and more.",
    "Every installed skill automatically becomes a slash command — type / to see them all.",
    "hermes skills install official/security/1password installs optional skills from the repo.",
    "Skills can restrict to specific OS platforms — some only load on macOS or Linux.",
    "skills.external_dirs in config.yaml lets you load skills from custom directories.",
    "The agent can create its own skills as procedural memory using skill_manage.",
    "The plan skill saves markdown plans under .hermes/plans/ in the active workspace.",

    # --- Cron & Scheduling ---
    "Cron jobs can attach skills: hermes cron add --skill blogwatcher \"Check for new posts\".",
    "Cron delivery targets include telegram, discord, slack, email, sms, and 12+ more platforms.",
    "If a cron response starts with [SILENT], delivery is suppressed — useful for monitoring-only jobs.",
    "Cron supports relative delays (30m), intervals (every 2h), cron expressions, and ISO timestamps.",
    "Cron jobs run in completely fresh agent sessions — prompts must be self-contained.",

    # --- Voice ---
    "Voice mode works with zero API keys if faster-whisper is installed (free local speech-to-text).",
    "Five TTS providers available: Edge TTS (free), ElevenLabs, OpenAI, NeuTTS (free local), MiniMax.",
    "/voice on enables voice mode in the CLI. Ctrl+B toggles push-to-talk recording.",
    "Streaming TTS plays sentences as they generate — you don't wait for the full response.",
    "Voice messages on Telegram, Discord, WhatsApp, and Slack are auto-transcribed.",

    # --- Gateway & Messaging ---
    "Hermes runs on 21 messaging platforms: Telegram, Discord, Slack, WhatsApp, Signal, Matrix, IRC, Microsoft Teams, email, and more.",
    "hermes gateway install sets it up as a system service that starts on boot.",
    "DingTalk uses Stream Mode — no webhooks or public URL needed.",
    "BlueBubbles brings iMessage to Hermes via a local macOS server.",
    "Webhook routes support HMAC validation, rate limiting, and event filtering.",
    "The API server exposes an OpenAI-compatible endpoint compatible with Open WebUI and LibreChat.",
    "Discord voice channel mode: the bot joins VC, transcribes speech, and talks back.",
    "group_sessions_per_user: true gives each person their own session in group chats.",
    "/sethome marks a chat as the home channel for cron job deliveries.",
    "The gateway supports inactivity-based timeouts — active agents can run indefinitely.",

    # --- Security ---
    "Dangerous command approval has 4 tiers: once, session, always (permanent allowlist), deny.",
    "Smart approval mode uses an LLM to auto-approve safe commands and flag dangerous ones.",
    "SSRF protection blocks private networks, loopback, link-local, and cloud metadata addresses.",
    "Tirith pre-exec scanning detects homograph URL spoofing and pipe-to-interpreter patterns.",
    "MCP subprocesses receive a filtered environment — only safe system vars pass through.",
    "Context files (.hermes.md, AGENTS.md) are security-scanned for prompt injection before loading.",
    "command_allowlist in config.yaml permanently approves specific shell command patterns.",

    # --- Context & Compression ---
    "Context auto-compresses when it reaches the threshold — memories are flushed and history summarized.",
    "The status bar turns yellow, then orange, then red as context fills up.",
    "SOUL.md is the agent's primary identity file — customize it to shape behavior.",
    "Hermes loads project context from .hermes.md, AGENTS.md, CLAUDE.md, or .cursorrules (first match).",
    "Subdirectory AGENTS.md files are discovered progressively as the agent navigates into folders.",
    "Context files are capped at 20,000 characters with smart head/tail truncation.",

    # --- Browser ---
    "Five browser providers: local Chromium, Browserbase, Browser Use, Camofox, and Firecrawl.",
    "Camofox is an anti-detection browser — Firefox fork with C++ fingerprint spoofing.",
    "browser_navigate returns a page snapshot automatically — no need to call browser_snapshot after.",
    "browser_vision with annotate=true overlays numbered labels on interactive elements.",

    # --- MCP ---
    "hermes mcp opens an interactive picker of Nous-approved MCPs you can install in one keystroke.",
    "hermes mcp catalog lists Nous-approved MCP servers shipped with the repo.",
    "hermes mcp install <name> installs a catalog entry, prompts for credentials, and lets you pick which of its tools to enable.",
    "MCP servers are configured in config.yaml — both stdio and HTTP transports supported.",
    "Per-server tool filtering: tools.include whitelists and tools.exclude blacklists specific tools.",
    "MCP servers auto-generate toolsets at runtime — hermes tools can toggle them per platform.",
    "MCP OAuth support: auth: oauth enables browser-based authorization with PKCE.",

    # --- Checkpoints & Rollback ---
    "Checkpoints have zero overhead when no files are modified — enabled by default.",
    "A pre-rollback snapshot is saved automatically so you can undo the undo.",
    "/rollback also undoes the conversation turn, so the agent doesn't remember rolled-back changes.",
    "Checkpoints use shadow repos in ~/.hermes/checkpoints/ — your project's .git is never touched.",

    # --- Batch & Data ---
    "batch_runner.py processes hundreds of prompts in parallel for training data generation.",
    "hermes chat -Q enables quiet mode for programmatic use — suppresses banner and spinner.",
    "Trajectory saving (--save-trajectories) captures full tool-use traces for model training.",

    # --- Plugins ---
    "Three plugin types: general (tools/hooks), memory providers, and context engines.",
    "hermes plugins install owner/repo installs plugins directly from GitHub.",
    "8 external memory providers available: Honcho, OpenViking, Mem0, Hindsight, and more.",
    "Plugin hooks include pre/post_tool_call, pre/post_llm_call, and transform_terminal_output for output canonicalization.",

    # --- Miscellaneous ---
    "Prompt caching (Anthropic) reduces costs by reusing cached system prompt prefixes.",
    "The agent auto-generates session titles in a background thread — zero latency impact.",
    "Smart model routing can auto-route simple queries to a cheaper model.",
    "Slash commands support prefix matching: /h resolves to /help, /mod to /model.",
    "Dragging a file path into the terminal auto-attaches images or sends as context.",
    ".worktreeinclude in your repo root lists gitignored files to copy into worktrees.",
    "hermes acp runs Hermes as an ACP server for VS Code, Zed, and JetBrains integration.",
    "Custom providers: save named endpoints in config.yaml under custom_providers.",
    "HERMES_EPHEMERAL_SYSTEM_PROMPT injects a system prompt that's never persisted to history.",
    "credential_pool_strategies supports fill_first, round_robin, least_used, and random rotation.",
    "hermes auth add nous or hermes auth add openai-codex sets up OAuth-based providers.",
    "The API server supports both Chat Completions and Responses API with server-side state.",
    "tool_preview_length: 0 in config shows full file paths in the spinner's activity feed.",
    "hermes status --deep runs deeper diagnostic checks across all components.",

    # --- Hidden Gems & Power-User Tricks ---
    "Cron jobs can attach a Python script (--script) whose stdout is injected into the prompt as context.",
    "Cron scripts live in ~/.hermes/scripts/ and run before the agent — perfect for data collection pipelines.",
    "prefill_messages_file in config.yaml injects few-shot examples into every API call, never saved to history.",
    "SOUL.md completely replaces the agent's default identity — rewrite it to make Hermes your own.",
    "SOUL.md is auto-seeded with a default personality on first run. Edit it to customize.",
    "/compress <focus topic> allocates 60-70% of the summary budget to your topic and aggressively trims the rest.",
    "On second+ compression, the compressor updates the previous summary instead of starting from scratch.",
    "Before a gateway session reset, Hermes auto-flushes important facts to memory in the background.",
    "network.force_ipv4: true in config.yaml fixes hangs on servers with broken IPv6 — monkey-patches socket.",
    "The terminal tool annotates common exit codes: grep returning 1 = 'No matches found (not an error)'.",
    "Failed foreground terminal commands auto-retry up to 3 times with exponential backoff (2s, 4s, 8s).",
    "Bare sudo commands are auto-rewritten to pipe SUDO_PASSWORD from .env — no interactive prompt needed.",
    "execute_code has built-in helpers: json_parse() for tolerant parsing, shell_quote(), and retry() with backoff.",
    "execute_code's 7 sandbox tools (web_search, terminal, read/write/search/patch) use RPC — never enter context.",
    "Reading the same file region 3+ times triggers a warning. At 4+, it's hard-blocked to prevent loops.",
    "write_file and patch detect if a file was externally modified since the last read and warn about staleness.",
    "V4A patch format supports Add File, Delete File, and Move File directives — not just Update.",
    "MCP servers can request LLM completions back via sampling — the agent becomes a tool for the server.",
    "MCP servers send notifications/tools/list_changed to trigger automatic tool re-registration without restart.",
    "delegate_task with acp_command: 'claude' spawns Claude Code as a child agent from any platform.",
    "Delegation has a heartbeat thread — child activity propagates to the parent, preventing gateway timeouts.",
    "When a provider returns HTTP 402 (payment required), the auxiliary client auto-falls back to the next one.",
    "agent.tool_use_enforcement steers models that describe actions instead of calling tools — auto for GPT/Codex.",
    "agent.restart_after_turn_timeout lets in-flight turns finish before /restart enters stop(); restart_drain_timeout is only the force-interrupt budget once stop() begins.",
    "agent.api_max_retries (default 3) controls how many times the agent retries a failed API call before surfacing the error — lower it for fast fallback.",
    "The gateway caches AIAgent instances per session — destroying this cache breaks Anthropic prompt caching.",
    "Any website can expose skills via /.well-known/skills/index.json — the skills hub discovers them automatically.",
    "The skills audit log at ~/.hermes/skills/.hub/audit.log tracks every install and removal operation.",
    "Stale git worktrees are auto-cleaned on startup: clean, fully-merged trees get pruned; dirty or unpushed work is always preserved.",
    "Profiles scope Hermes state via HERMES_HOME; host tool subprocesses keep your real HOME unless terminal.home_mode is profile.",
    "HERMES_HOME_MODE env var (octal, e.g. 0701) sets custom directory permissions for web server traversal.",
    "Container mode: place .container-mode in HERMES_HOME and the host CLI auto-execs into the container.",
    "Ctrl+C has 5 priority tiers: cancel recording → cancel prompts → cancel picker → interrupt agent → exit.",
    "Every interrupt during an agent run is logged to ~/.hermes/interrupt_debug.log with timestamps.",
    "BROWSER_CDP_URL connects browser tools to any running Chromium-family browser — accepts WebSocket, HTTP, or host:port.",
    "BROWSERBASE_ADVANCED_STEALTH=true enables advanced anti-detection with custom Chromium (Scale Plan).",
    "The CLI auto-switches to compact mode in terminals narrower than 80 columns.",
    "Quick commands support two types: exec (run shell command directly) and alias (redirect to another command).",
    "Per-task delegation model: delegation.model and delegation.provider in config route subagents to cheaper models.",
    "delegation.reasoning_effort independently controls thinking depth for subagents.",
    "display.platforms in config.yaml allows per-platform display overrides: {telegram: {tool_progress: all}}.",
    "human_delay.mode in config simulates human typing speed — configurable min_ms/max_ms range.",
    "Config version migrations run automatically on load — new config keys appear without manual intervention.",
    "GPT and Codex models get special system prompt guidance for tool discipline and mandatory tool use.",
    "Gemini models get tailored directives for absolute paths, parallel tool calls, and non-interactive commands.",
    "context.engine in config.yaml can be set to a plugin name for alternative context management strategies.",
    "Browser page snapshots over 15,000 characters are truncated or auto-summarized; the full snapshot is saved to cache/web for read_file paging.",
    "The compressor does a cheap pre-pass: tool outputs over 200 chars are replaced with placeholders before the LLM runs.",
    "When compression fails, further attempts are paused for 10 minutes to avoid API hammering.",
    "Long dangerous commands (>70 chars) get a 'view' option in the approval prompt to see the full text first.",
    "Audio level visualization shows ▁▂▃▄▅▆▇ bars during voice recording based on microphone RMS levels.",
    "Profile names cannot collide with existing PATH binaries — 'hermes profile create ls' would be rejected.",
    "hermes profile create backup --clone-all copies everything (config, keys, SOUL.md, memories, skills, sessions).",
    "The voice record key is configurable via voice.record_key in config.yaml — not just Ctrl+B.",
    ".cursorrules and .cursor/rules/*.mdc files are auto-detected and loaded as project context.",
    "Context files support 10+ prompt injection patterns — invisible Unicode, 'ignore instructions', exfil attempts.",
    "GPT-5 and Codex use 'developer' role instead of 'system' in the message format.",
    "Per-task auxiliary overrides: auxiliary.vision.provider, auxiliary.compression.model, etc. in config.yaml.",
    "The auxiliary client treats 'main' as a provider alias — resolves to your actual primary provider + model.",
    "hermes claw migrate --dry-run previews OpenClaw migration without writing anything.",
    "File paths pasted with quotes or escaped spaces are handled automatically — no manual cleanup needed.",
    "Slash commands never trigger the large-paste collapse — /command with big arguments works correctly.",
    "In interrupt mode, slash commands typed during agent execution bypass interrupt logic and run immediately.",
    "HERMES_DEV=1 bypasses container mode detection for local development.",
    "Each MCP server gets its own toolset (mcp-servername) that can be toggled independently via hermes tools.",
    "MCP ${ENV_VAR} placeholders in config are resolved at server spawn — including vars from ~/.hermes/.env.",
    "Skills from trusted repos (NousResearch) get a 'trusted' security level; community skills get extra scanning.",
    "The skills quarantine at ~/.hermes/skills/.hub/quarantine/ holds skills pending security review.",

    # --- Advanced Slash Commands ---
    '/steer <prompt> injects a note after the next tool call — nudge direction mid-task without interrupting.',
    '/goal <text> sets a standing Ralph-loop objective — Hermes auto-continues turn after turn until a judge says done.',
    '/snapshot create [label] saves a full state snapshot of Hermes config; /snapshot restore <id> reverts later.',
    '/copy [N] copies the last assistant response to your clipboard, or the Nth-from-last with a number.',
    '/redraw forces a full UI repaint, fixing terminal drift after tmux resize or mouse selection artifacts.',
    '/agents (alias /tasks) shows active agents and running background tasks across the current session.',
    '/footer toggles the gateway footer on final replies showing model, context %, and cwd.',
    '/busy queue|steer|interrupt controls what pressing Enter does while Hermes is working.',
    '/topic in Telegram DMs enables user-managed multi-session topic mode — /topic <id> restores past sessions inline.',
    '/approve session|always runs a pending dangerous command with your chosen trust scope; /deny rejects it.',
    '/restart gracefully restarts the gateway after draining active runs, then pings the requester when back up.',
    '/kanban boards switch <slug> changes the active multi-project Kanban board from inside chat.',
    '/reload reloads ~/.hermes/.env into the running session — pick up new API keys without restarting.',

    # --- Cron (no-agent & scripts) ---
    'cronjob with no_agent=True runs a script on schedule and sends its stdout directly — zero tokens, zero LLM.',
    'An empty cron script stdout means silent tick — nothing is delivered, perfect for threshold watchdogs.',
    "HERMES_CRON_MAX_PARALLEL (default 4) caps how many cron jobs run per tick so bursts don't saturate your keys.",

    # --- Gateway Hooks ---
    'Gateway hooks live under ~/.hermes/hooks/<name>/ with HOOK.yaml + handler.py — handler must be named `handle`.',
    'Hook events include gateway:startup, session:start, agent:step, and command:* wildcard subscriptions.',
    'Drop a ~/.hermes/BOOT.md checklist and a gateway:startup hook runs it as a one-shot agent every boot.',

    # --- Curator ---
    'hermes curator run --dry-run previews what the curator would archive or consolidate without mutating anything.',
    "hermes curator pin <skill> hard-fences a skill against both auto-archival and the agent's skill_manage tool.",
    'hermes curator rollback restores skills from a pre-run snapshot — backups live under skills/.curator_backups/.',

    # --- Credential Pools & Routing ---
    'hermes auth reset <provider> clears all cooldowns and exhaustion flags on a credential pool.',
    'credential_pool_strategies.<provider>: round_robin cycles keys evenly instead of the fill_first default.',
    'use_gateway: true per-tool routes web, image, tts, or browser through your Nous subscription — no extra keys.',
    'provider_routing.data_collection: deny excludes data-storing providers on OpenRouter.',
    'provider_routing.require_parameters: true only routes to providers that support every param in your request.',

    # --- TUI & Dashboard ---
    'HERMES_TUI_RESUME=1 auto-re-attaches to the most recent TUI session on launch — handy after SSH drops.',
    "HERMES_TUI_THEME=light|dark|<hex> forces the TUI theme on terminals that don't set COLORFGBG.",
    'Ctrl+G or Ctrl+X Ctrl+E in the TUI opens the input buffer in $EDITOR for long multi-line prompts.',
    'The TUI renders LaTeX inline — $E=mc^2$ becomes Unicode math instead of raw TeX.',
    'hermes dashboard launches a local web UI at 127.0.0.1:9119 — zero data leaves localhost.',
    'hermes dashboard embeds the full Hermes TUI in your browser via xterm.js and a WebSocket PTY.',
    'Drop a YAML in ~/.hermes/dashboard-themes/ with two palette colors to reskin the entire dashboard.',
    'Dashboard plugins are drop-in: manifest.json + JS bundle in ~/.hermes/dashboard-plugins/ — no npm build required.',
    'layoutVariant: cockpit in a dashboard theme adds a 260px left rail that plugins can populate via the sidebar slot.',

    # --- Env Vars & Config Gates ---
    "display.tool_progress_command: true exposes /verbose on messaging platforms; it's CLI-only by default.",
    'HERMES_BACKGROUND_NOTIFICATIONS=result only pings when background tasks finish (vs all/error/off).',
    'HERMES_WRITE_SAFE_ROOT restricts write_file/patch to directory prefixes; multiple paths via os.pathsep (: or ;).',
    'HERMES_IGNORE_RULES skips auto-injection of AGENTS.md, SOUL.md, .cursorrules, memory, and preloaded skills.',
    'HERMES_ACCEPT_HOOKS auto-approves unseen shell hooks declared in config.yaml without a TTY prompt.',
    'auxiliary.goal_judge.model routes the /goal judge to a cheap fast model to keep loop cost near zero.',
    'Checkpoints skip directories with more than 50,000 files to avoid slow git operations on massive monorepos.',

    # --- TTS ---
    'tts.provider: piper runs 44-language local TTS on CPU — voices auto-download to ~/.hermes/cache/piper-voices/.',
    'tts.providers.<name>.type: command wires any CLI TTS engine with {input_path} and {output_path} placeholders.',

    # --- API Server & Proxy ---
    'API_SERVER_ENABLED=true runs an OpenAI-compatible endpoint alongside the gateway for Open WebUI and LibreChat.',
    'GATEWAY_PROXY_URL runs a split setup: platform I/O locally, agent work delegated to a remote API server.',

    # --- Platform-specific ---
    'MATRIX_DEVICE_ID pins a stable device ID for E2EE — without it, keys rotate every start and historic decrypt breaks.',
    'TELEGRAM_WEBHOOK_SECRET is required whenever TELEGRAM_WEBHOOK_URL is set — generate with openssl rand -hex 32.',

    # --- Batch ---
    "batch_runner.py --resume content-matches completed prompts by text so dataset reorders don't re-run finished work.",

    # --- Less-Known Slash Commands ---
    '/new starts a fresh session in place (alias /reset) — fresh session ID, clean history, CLI stays open.',
    '/clear wipes the terminal screen AND starts a new session — one shortcut for a visual reset.',
    '/history prints the current conversation in-line without leaving the CLI — useful for a quick re-read.',
    '/save writes the current conversation to disk without ending the session.',
    '/status shows session info at a glance: ID, title, model, token usage, and elapsed time.',
    '/image <path> attaches a local image file for your next prompt without pasting or drag-and-drop.',
    '/platforms shows gateway and messaging-platform connection status right from inside chat.',
    '/commands paginates the full slash-command + installed-skill list — useful on platforms without tab completion.',
    '/toolsets lists every available toolset so you know what -t/--toolsets accepts.',
    '/voice tts toggles TTS-only mode — agent replies out loud but you still type your prompts.',
    '/reload-skills re-scans ~/.hermes/skills/ so drop-in skills appear without restarting the session.',
    '/indicator kaomoji|emoji|unicode|ascii picks the TUI busy-indicator style shown during agent runs.',
    '/debug uploads a support bundle (system info + logs) and returns shareable links — works in chat too.',

    # --- CLI Subcommands & Flags ---
    'hermes -z "<prompt>" is the purest one-shot: final answer on stdout, nothing else — ideal for piping in scripts.',
    'hermes chat --pass-session-id injects the session ID into the system prompt so the agent can self-reference it.',
    'hermes chat --image path/to/pic.png attaches a local image to a single -q query without a separate upload step.',
    'hermes chat --ignore-user-config skips the active user config — reproducible bug reports and CI runs.',
    "hermes chat --source tool tags programmatic chats so they don't clutter hermes sessions list.",
    'hermes dump --show-keys includes redacted API key fingerprints for deeper support debugging.',
    'hermes sessions rename <ID> "new title" renames any past session; hermes sessions delete <ID> removes one.',
    'hermes import restores a full Hermes backup zip; session JSON/JSONL exports import from the dashboard Sessions page.',
    'hermes fallback manages the fallback_model chain interactively — no hand-editing config.yaml.',
    'hermes pairing rotates the DM pairing token — the first messager after rotation claims access to the bot.',
    'hermes setup walks first-time users through provider, keys, and platform wiring in one interactive flow.',
    'hermes status --deep runs the full health sweep across every component; plain hermes status is the quick view.',

    # --- Agent Behavior Env Vars ---
    'HERMES_AGENT_TIMEOUT=0 disables the gateway inactivity kill for a running agent — use for long research runs.',
    'HERMES_ENABLE_PROJECT_PLUGINS=1 auto-loads repo-local plugins from ./.hermes/plugins/ — trust-gated by design.',
    "HERMES_DISABLE_FILE_STATE_GUARD=1 turns off the 'file changed since you read it' guard on patch and write_file.",
    'HERMES_ALLOW_PRIVATE_URLS=true lets web tools hit localhost and private networks — off by default in gateway mode.',
    'HERMES_OPTIONAL_SKILLS=name1,name2 auto-installs extra optional-catalog skills on first run per profile.',
    'HERMES_BUNDLED_SKILLS points at a custom bundled-skill tree — used by Homebrew and Nix packaging.',
    'HERMES_DUMP_REQUEST_STDOUT=1 dumps every API request payload to stdout instead of log files.',
    'HERMES_OAUTH_TRACE=1 logs redacted OAuth token exchange and refresh attempts for debugging provider auth.',
    'HERMES_STREAM_RETRIES (default 3) controls mid-stream reconnect attempts on transient network errors.',

    # --- Gateway Behavior Env Vars ---
    'HERMES_GATEWAY_BUSY_ACK_ENABLED=false silences the ⚡/⏳/⏩ ack messages when a user messages a busy agent.',
    'HERMES_AGENT_NOTIFY_INTERVAL (default 180s) sets how often the gateway pings with progress on long turns.',
    'HERMES_RESTART_DRAIN_TIMEOUT (default 900s) caps how long /restart waits for in-flight runs before forcing.',
    'HERMES_CHECKPOINT_TIMEOUT (default 30s) caps filesystem checkpoint creation — raise it on huge monorepos.',

    # --- Auxiliary Tasks & Image Generation ---
    'image_gen.model in config.yaml picks the FAL model: flux-2/klein, gpt-image-2, nano-banana-pro, and more.',
    'image_gen.provider routes image generation through a plugin (OpenAI Images, Codex, FAL) instead of the default.',
    'AUXILIARY_VISION_BASE_URL + AUXILIARY_VISION_API_KEY point vision analysis at any OpenAI-compatible endpoint.',

    # --- Security ---
    'security.tirith_fail_open: false makes Hermes block commands when the tirith scanner itself errors out.',
    'TIRITH_FAIL_OPEN env var overrides the tirith_fail_open config — a quick toggle without editing config.yaml.',

    # --- Sessions & Source Tags ---
    '--source tool chats are excluded from hermes sessions list by default — set --source explicitly to see them.',
    'Session IDs are timestamp-prefixed (20250305_091523_abcd) so sorting works naturally in ls and jq.',

    # --- Misc ---
    'API_SERVER_MODEL_NAME customizes the model name on /v1/models — essential for multi-profile Open WebUI setups.',
    'Dashboard plugins are served from /dashboard-plugins/<name>/ — drop files into ~/.hermes/dashboard-plugins/.',
]


TIPS_ZH = [
    # --- 斜杠命令 ---
    "/background <提示>（别名 /bg 或 /btw）在独立会话中运行任务，当前会话保持空闲。",
    "/branch 派生当前会话，让你在不丢失进度的情况下探索不同方向。",
    "/compress 手动压缩对话上下文，适合内容变长时使用。",
    "/rollback 列出文件系统检查点 — 可将代理修改过的文件恢复到任意先前状态。",
    "/rollback diff 2 预览自检查点 2 以来的改动，不做任何恢复。",
    "/rollback 2 src/file.py 从指定检查点恢复单个文件。",
    "/title \"my project\" 为会话命名 — 之后可用 /resume 或 hermes -c 恢复。",
    "/resume 在之前命名的会话中接着上次继续。",
    "/queue <提示> 将消息排队到下一轮，不打断当前一轮。",
    "/undo 从对话中移除最后一组用户/助手交流。",
    "/retry 重新发送你的最后一条消息 — 当代理的回复不太对时很有用。",
    "/verbose 循环切换工具进度显示：off → new → all → verbose。",
    "/reasoning high 提高模型的思考深度。/reasoning show 显示推理内容。",
    "/fast 切换优先处理以获得更快的 API 响应（取决于提供方）。",
    "/yolo 跳过本会话剩余的所有危险命令批准提示。",
    "/model 让你在会话中途切换模型 — 试试 /model sonnet 或 /model gpt-5。",
    "/model --global 永久更改你的默认模型。",
    "/personality pirate 设置有趣的个性 — 从 kawaii 到 shakespeare 共 14 种内置选项。",
    "/skin 更改 CLI 主题 — 试试 ares、mono、slate、poseidon 或 charizard。",
    "/statusbar 切换常驻状态栏，显示模型、令牌、上下文使用率、费用和时长。",
    "/tools disable browser 临时移除当前会话的浏览器工具。",
    "/browser connect 通过 CDP 将浏览器工具附加到你正在运行的 Chromium 系浏览器。",
    "/plugins 列出已安装的插件及其状态。",
    "/cron 管理定时任务 — 设置可投递到任何平台的周期性提示。",
    "/reload-mcp 无需重启即可热重载 MCP 服务器配置。",
    "/usage 显示令牌用量、费用明细和会话时长。",
    "/insights 显示最近 30 天的用量分析。",
    "/paste 检查剪贴板中的图片并附加到你的下一条消息。",
    "/profile 显示当前激活的配置文件及其主目录。",
    "/config 一览当前配置。",
    "/stop 杀掉代理派生的所有后台进程。",

    # --- @ 上下文引用 ---
    "@file:path/to/file.py 将文件内容直接注入你的消息。",
    "@file:main.py:10-50 只注入文件第 10-50 行。",
    "@folder:src/ 注入目录树列表。",
    "@diff 将你的未暂存 git 更改注入消息。",
    "@staged 注入你的已暂存 git 更改（git diff --staged）。",
    "@git:5 注入最近 5 次提交及完整补丁。",
    "@url:https://example.com 获取并注入网页内容。",
    "输入 @ 触发文件系统路径补全 — 交互式导航到任意文件。",
    "组合多个引用：\"Review @file:main.py and @file:test.py for consistency.\"",

    # --- 快捷键 ---
    "Alt+Enter 插入换行以支持多行输入。（Windows Terminal 会拦截 Alt+Enter — 改用 Ctrl+Enter。）",
    "Ctrl+C 打断代理。2 秒内连按两次强制退出。",
    "Ctrl+Z 将 Hermes 挂起到后台 — 在 shell 中运行 fg 恢复。",
    "Tab 接受自动建议的幽灵文本或自动补全斜杠命令。",
    "在代理工作时输入新消息可打断并重定向它。",
    "Alt+V 将剪贴板中的图片粘贴到对话中。",
    "粘贴 5 行以上自动保存到文件，并插入紧凑引用。",

    # --- CLI 标志 ---
    "hermes -c 恢复最近的 CLI 会话。hermes -c \"project name\" 按标题恢复。",
    "hermes -w 创建隔离的 git worktree — 非常适合并行代理工作流。",
    "hermes -w -q \"Fix issue #42\" 结合 worktree 隔离与一次性查询。",
    "hermes chat -t web,terminal 只为专注会话启用特定工具集。",
    "hermes chat -s github-pr-workflow 启动时预加载技能。",
    "hermes chat -q \"query\" 运行单次非交互查询并退出。",
    "hermes chat --max-turns 1000 覆盖每轮默认的 500 次迭代限制。",
    "hermes chat --checkpoints 在每次破坏性文件更改前启用文件系统快照。",
    "hermes --yolo 绕过整个会话的所有危险命令批准提示。",
    "hermes chat --source telegram 为会话打标签，便于在 hermes sessions list 中过滤。",
    "hermes -p work chat 在特定配置下运行，不改变默认配置。",

    # --- CLI 子命令 ---
    "hermes doctor --fix 诊断并自动修复配置和依赖问题。",
    "hermes dump 输出紧凑的设置摘要 — 非常适合 bug 报告。",
    "hermes config set KEY VALUE 自动将密钥路由到 .env，其余一切路由到 config.yaml。",
    "hermes config edit 在默认编辑器中打开 config.yaml。",
    "hermes config check 扫描缺失或过时的配置选项。",
    "hermes sessions browse 打开带搜索的交互式会话选择器。",
    "hermes sessions stats 按平台和数据库大小显示会话数。",
    "hermes sessions prune --older-than 30 清理旧会话。",
    "hermes skills search react --source skills-sh 搜索 skills.sh 公共目录。",
    "hermes skills check 扫描已安装的 hub 技能是否有上游更新。",
    "hermes skills tap add myorg/skills-repo 添加自定义 GitHub 技能源。",
    "hermes skills snapshot export setup.json 导出技能配置，用于备份或分享。",
    "hermes mcp add github --command npx 从命令行添加 MCP 服务器。",
    "hermes mcp serve 让 Hermes 本身作为 MCP 服务器供其他代理使用。",
    "hermes auth add 让你添加多个 API 密钥用于凭据池轮换。",
    "hermes completion bash >> ~/.bashrc 为所有命令和配置启用 Tab 补全。",
    "hermes logs -f 实时跟踪 agent.log。--level WARNING --since 1h 过滤输出。",
    "hermes backup 创建整个 Hermes 主目录的 zip 备份。",
    "hermes profile create coder 创建隔离配置，它本身会成为一个命令。",
    "hermes profile create work --clone 将当前配置和密钥复制到新配置。",
    "hermes update 自动将新的捆绑技能同步到所有配置。",
    "hermes gateway install 将 Hermes 设置为系统服务（systemd/launchd）。",
    "hermes memory setup 让你配置外部记忆提供方（Honcho、Mem0 等）。",
    "hermes webhook subscribe 创建带 HMAC 校验的事件驱动 webhook 路由。",
    "省钱：hermes tools 禁用未使用的工具，hermes skills config 精简技能。",
    "/reasoning low 或 /reasoning minimal 将思考深度降到默认（medium）以下 — 更快、更便宜的响应。",
    "hermes models 将视觉、压缩和辅助任务路由到更便宜的模型 — 不降级主聊天模型即可减少 85%+ 的后台令牌成本。",

    # --- 配置 ---
    "在 config.yaml 中设置 display.bell_on_complete: true，长任务完成时听到铃声。",
    "设置 display.streaming: true，实时看到模型生成时的令牌。",
    "设置 display.show_reasoning: true 观看模型的思维链推理。",
    "设置 display.compact: true 减少输出空白，信息更密集。",
    "设置 display.busy_input_mode: queue 将消息排队而非打断代理，或设为 steer 通过 /steer 在运行中注入。",
    "设置 display.resume_display: minimal 跳过会话恢复时的完整对话回顾。",
    "设置 compression.threshold: 0.50 控制自动压缩何时触发（默认：上下文的 50%）。",
    "设置 agent.max_turns: 1000 让代理每轮可执行更多工具调用步骤。",
    "设置 file_read_max_chars: 200000 增加每次 read_file 调用的最大内容量。",
    "设置 approvals.mode: smart 让 LLM 自动批准安全命令、自动拒绝危险命令。",
    "在 config.yaml 中设置 fallback_model，自动故障转移到备用提供方。",
    "设置 privacy.redact_pii: true，发送给 LLM 前对用户 ID 和电话号码做哈希。",
    "设置 browser.record_sessions: true 自动将浏览器会话录制成 WebM 视频。",
    "在 config.yaml 中设置 worktree: true 始终创建 git worktree（同 hermes -w）。",
    "设置 security.website_blocklist.enabled: true 阻止特定域名访问 web 工具。",
    "设置 cron.wrap_response: false 直接交付代理原始输出，不带 cron 页眉/页脚。",
    "HERMES_TIMEZONE 用任意 IANA 时区字符串覆盖服务器时区。",
    "config.yaml 支持环境变量替换：使用 ${VAR_NAME} 语法。",
    "config.yaml 中的快速命令零令牌消耗地即时运行 shell 命令。",
    "自定义个性可在 config.yaml 的 agent.personalities 下定义。",
    "provider_routing 控制 OpenRouter 提供方排序、白名单和黑名单。",

    # --- 工具与能力 ---
    "execute_code 运行可编程调用 Hermes 工具的 Python 脚本 — 结果不进入上下文。",
    "delegate_task 默认派生最多 3 个并发子代理（delegation.max_concurrent_children），各自隔离上下文并行工作。",
    "web_extract 支持 PDF URL — 传入任意 PDF 链接即可转为 markdown。",
    "search_files 由 ripgrep 驱动，比 grep 更快 — 用它替代终端 grep。",
    "patch 使用 9 种模糊匹配策略，细微空白差异不会破坏编辑。",
    "patch 支持 V4A 格式，一次调用批量编辑多个文件。",
    "read_file 找不到文件时会建议相似文件名。",
    "read_file 自动去重 — 重复读取未变化的文件返回轻量桩。",
    "browser_vision 截图并用 AI 分析 — 适用于验证码和视觉内容。",
    "browser_console 可在页面上下文中执行 JavaScript 表达式。",
    "image_generate 使用 FLUX 2 Pro 生成图像并自动 2 倍放大。",
    "text_to_speech 将文本转为音频 — 在 Telegram 上以语音气泡播放。",
    "send_message 可从会话内触达任何已连接的消息平台。",
    "todo 工具帮助代理在会话中跟踪复杂的多步骤任务。",
    "session_search 对所有过去的对话执行全文搜索。",
    "代理会自动将偏好、纠正和环境事实保存到记忆。",
    "/moa 将一条困难提示路由到你的 Mixture of Agents 模型组。",
    "终端命令支持后台模式 + notify_on_complete，适合长任务。",
    "终端后台进程支持 watch_patterns，在特定输出行时提醒。",
    "终端工具支持 6 种后端：local、Docker、SSH、Modal、Daytona 和 Singularity。",

    # --- 配置（Profiles）---
    "每个配置有自己的 config、API 密钥、记忆、会话、技能和定时任务。",
    "配置名会成为 shell 命令 — 'hermes profile create coder' 创建 'coder' 命令。",
    "hermes profile export coder -o backup.tar.gz 创建可移植的配置归档。",
    "如果两个配置意外共享机器人令牌，第二个网关会以明确错误被阻止。",

    # --- 会话 ---
    "会话在首次交流后自动生成描述性标题 — 无需手动命名。",
    "会话标题支持谱系：\"my project\" → \"my project #2\" → \"my project #3\"。",
    "退出时 Hermes 打印带会话 ID 和统计信息的恢复命令。",
    "hermes sessions export backup.jsonl 导出所有会话用于备份或分析。",
    "hermes -r SESSION_ID 按 ID 恢复任意特定历史会话。",

    # --- 记忆 ---
    "记忆是冻结快照 — 更改只在下次会话开始时出现在系统提示中。",
    "记忆条目会自动扫描提示注入和窃取模式。",
    "代理有两个记忆库：个人笔记（约 2200 字符）和用户画像（约 1375 字符）。",
    "你给代理的纠正（\"no, do it this way\"）常常自动保存到记忆。",

    # --- 技能 ---
    "内置 80+ 技能，涵盖 github、creative、mlops、productivity、research 等。",
    "每个已安装技能自动成为斜杠命令 — 输入 / 查看全部。",
    "hermes skills install official/security/1password 从仓库安装可选技能。",
    "技能可限制特定 OS 平台 — 有些只在 macOS 或 Linux 上加载。",
    "config.yaml 中的 skills.external_dirs 让你从自定义目录加载技能。",
    "代理可以使用 skill_manage 创建自己的技能作为程序性记忆。",
    "plan 技能将 markdown 计划保存到活动工作区的 .hermes/plans/。",

    # --- 定时任务与调度 ---
    "定时任务可附加技能：hermes cron add --skill blogwatcher \"Check for new posts\"。",
    "定时任务投递目标包括 telegram、discord、slack、email、sms 等 12+ 平台。",
    "如果 cron 响应以 [SILENT] 开头，投递被抑制 — 适合纯监控任务。",
    "Cron 支持相对延迟（30m）、间隔（every 2h）、cron 表达式和 ISO 时间戳。",
    "定时任务在全新代理会话中运行 — 提示必须自包含。",

    # --- 语音 ---
    "安装 faster-whisper 后语音模式零 API 密钥可用（免费本地语音转文字）。",
    "五种 TTS 提供方：Edge TTS（免费）、ElevenLabs、OpenAI、NeuTTS（免费本地）、MiniMax。",
    "/voice on 在 CLI 中启用语音模式。Ctrl+B 切换按下说话录音。",
    "流式 TTS 边生成边播放句子 — 无需等待完整响应。",
    "Telegram、Discord、WhatsApp 和 Slack 上的语音消息自动转写。",

    # --- 网关与消息 ---
    "Hermes 运行在 21 个消息平台：Telegram、Discord、Slack、WhatsApp、Signal、Matrix、IRC、Microsoft Teams、email 等。",
    "hermes gateway install 将其设置为开机启动的系统服务。",
    "钉钉使用 Stream 模式 — 无需 webhook 或公网 URL。",
    "BlueBubbles 通过本地 macOS 服务器将 iMessage 接入 Hermes。",
    "Webhook 路由支持 HMAC 校验、限流和事件过滤。",
    "API 服务器暴露兼容 OpenAI 的端点，兼容 Open WebUI 和 LibreChat。",
    "Discord 语音频道模式：机器人加入语音频道、转写语音并回话。",
    "group_sessions_per_user: true 让群聊中每人拥有自己的会话。",
    "/sethome 将聊天标记为定时任务投递的默认频道。",
    "网关支持基于空闲的超时 — 活跃代理可无限运行。",

    # --- 安全 ---
    "危险命令批准有 4 档：一次、会话、始终（永久白名单）、拒绝。",
    "智能批准模式用 LLM 自动批准安全命令并标记危险命令。",
    "SSRF 防护阻止私有网络、回环、链路本地和云元数据地址。",
    "Tirith 预执行扫描检测同形异义 URL 欺骗和管道到解释器的模式。",
    "MCP 子进程接收过滤后的环境 — 只有安全系统变量通过。",
    "上下文文件（.hermes.md、AGENTS.md）加载前经提示注入安全扫描。",
    "config.yaml 中的 command_allowlist 永久批准特定的 shell 命令模式。",

    # --- 上下文与压缩 ---
    "上下文达到阈值时自动压缩 — 记忆被刷新、历史被总结。",
    "状态栏随上下文填充依次变黄、橙、红。",
    "SOUL.md 是代理的主要身份文件 — 自定义它来塑造行为。",
    "Hermes 从 .hermes.md、AGENTS.md、CLAUDE.md 或 .cursorrules 加载项目上下文（首个匹配）。",
    "子目录 AGENTS.md 文件在代理进入文件夹时逐步发现。",
    "上下文文件上限 20,000 字符，带智能头/尾截断。",

    # --- 浏览器 ---
    "五种浏览器提供方：本地 Chromium、Browserbase、Browser Use、Camofox 和 Firecrawl。",
    "Camofox 是反检测浏览器 — 带 C++ 指纹欺骗的 Firefox 分支。",
    "browser_navigate 自动返回页面快照 — 之后无需再调用 browser_snapshot。",
    "browser_vision 带 annotate=true 时在交互元素上叠加编号标签。",

    # --- MCP ---
    "hermes mcp 打开 Nous 批准 MCP 的交互式选择器，一键安装。",
    "hermes mcp catalog 列出仓库随附的 Nous 批准 MCP 服务器。",
    "hermes mcp install <name> 安装目录条目、提示输入凭据并让你选择启用哪些工具。",
    "MCP 服务器在 config.yaml 中配置 — 支持 stdio 和 HTTP 两种传输。",
    "按服务器过滤工具：tools.include 白名单、tools.exclude 黑名单。",
    "MCP 服务器运行时自动生成工具集 — hermes tools 可按平台切换。",
    "MCP OAuth 支持：auth: oauth 启用带 PKCE 的浏览器授权。",

    # --- 检查点与回滚 ---
    "未修改文件时检查点零开销 — 默认启用。",
    "回滚前快照自动保存，让你可以撤销撤销。",
    "/rollback 同时撤销对话轮次，代理不会记得已回滚的更改。",
    "检查点使用 ~/.hermes/checkpoints/ 下的影子仓库 — 从不碰项目的 .git。",

    # --- 批处理与数据 ---
    "batch_runner.py 并行处理数百个提示，用于训练数据生成。",
    "hermes chat -Q 启用安静模式供程序化使用 — 抑制横幅和转圈。",
    "轨迹保存（--save-trajectories）捕获完整工具调用轨迹用于模型训练。",

    # --- 插件 ---
    "三种插件类型：通用（工具/钩子）、记忆提供方和上下文引擎。",
    "hermes plugins install owner/repo 直接从 GitHub 安装插件。",
    "8 个外部记忆提供方：Honcho、OpenViking、Mem0、Hindsight 等。",
    "插件钩子包括 pre/post_tool_call、pre/post_llm_call 和 transform_terminal_output 输出规范化。",

    # --- 杂项 ---
    "提示缓存（Anthropic）通过复用缓存的系统提示前缀降低成本。",
    "代理在后台线程自动生成会话标题 — 零延迟影响。",
    "智能模型路由可将简单查询自动路由到更便宜的模型。",
    "斜杠命令支持前缀匹配：/h 解析为 /help，/mod 解析为 /model。",
    "将文件路径拖入终端自动附加图片或以上下文发送。",
    "仓库根部的 .worktreeinclude 列出要复制进 worktree 的 gitignore 文件。",
    "hermes acp 让 Hermes 作为 ACP 服务器运行，集成 VS Code、Zed 和 JetBrains。",
    "自定义提供方：在 config.yaml 的 custom_providers 下保存命名端点。",
    "HERMES_EPHEMERAL_SYSTEM_PROMPT 注入永不写入历史的系统提示。",
    "credential_pool_strategies 支持 fill_first、round_robin、least_used 和 random 轮换。",
    "hermes auth add nous 或 hermes auth add openai-codex 设置基于 OAuth 的提供方。",
    "API 服务器支持 Chat Completions 和带服务端状态的 Responses API。",
    "config 中 tool_preview_length: 0 在转圈活动流中显示完整文件路径。",
    "hermes status --deep 跨所有组件运行更深入的诊断检查。",

    # --- 隐藏宝石与高级技巧 ---
    "定时任务可附加 Python 脚本（--script），其 stdout 作为上下文注入提示。",
    "Cron 脚本位于 ~/.hermes/scripts/，在代理之前运行 — 非常适合数据收集流水线。",
    "config.yaml 中的 prefill_messages_file 向每次 API 调用注入 few-shot 示例，从不写入历史。",
    "SOUL.md 完全替换代理的默认身份 — 重写它让 Hermes 成为你自己的。",
    "SOUL.md 首次运行自动播种默认个性。编辑它来自定义。",
    "/compress <focus topic> 将 60-70% 的总结预算分配给你的主题，并激进修剪其余部分。",
    "第二次及以后的压缩中，压缩器更新先前总结而不是从头开始。",
    "网关会话重置前，Hermes 后台自动将重要事实冲刷到记忆。",
    "config.yaml 中 network.force_ipv4: true 修复 IPv6 损坏服务器上的卡死 — monkey-patch socket。",
    "终端工具注释常见退出码：grep 返回 1 = 'No matches found (not an error)'。",
    "前台终端命令失败自动重试最多 3 次，指数退避（2s、4s、8s）。",
    "裸 sudo 命令自动重写为从 .env 管道输入 SUDO_PASSWORD — 无需交互提示。",
    "execute_code 内置助手：json_parse() 宽容解析、shell_quote() 和带退避的 retry()。",
    "execute_code 的 7 个沙箱工具（web_search、terminal、read/write/search/patch）使用 RPC — 从不进入上下文。",
    "同一文件区域读取 3 次以上触发警告。4 次以上硬阻断以防死循环。",
    "write_file 和 patch 检测文件自上次读取后是否被外部修改并警告过期。",
    "V4A 补丁格式支持 Add File、Delete File 和 Move File 指令 — 不只是 Update。",
    "MCP 服务器可通过 sampling 请求 LLM 补全 — 代理成为服务器的工具。",
    "MCP 服务器发送 notifications/tools/list_changed 触发无需重启的自动工具重注册。",
    "delegate_task 带 acp_command: 'claude' 可从任意平台派生 Claude Code 作为子代理。",
    "委派有心跳线程 — 子代理活动传播到父级，防止网关超时。",
    "提供方返回 HTTP 402（需要付款）时，辅助客户端自动回退到下一个。",
    "agent.tool_use_enforcement 引导只描述动作而不调用工具的模型 — GPT/Codex 自动启用。",
    "agent.restart_after_turn_timeout 让进行中的轮次在 /restart 进入 stop() 前完成；restart_drain_timeout 只是 stop() 开始后的强制打断预算。",
    "agent.api_max_retries（默认 3）控制代理在报错前重试失败 API 调用的次数 — 降低它可快速回退。",
    "网关按会话缓存 AIAgent 实例 — 销毁此缓存会破坏 Anthropic 提示缓存。",
    "任何网站可通过 /.well-known/skills/index.json 暴露技能 — 技能中心自动发现。",
    "~/.hermes/skills/.hub/audit.log 的技能审计日志跟踪每次安装和移除。",
    "过期 git worktree 启动时自动清理：干净且完全合并的树被修剪；脏或未推送的工作始终保留。",
    "配置通过 HERMES_HOME 限定 Hermes 状态；主机工具子进程保留真实 HOME，除非 terminal.home_mode 为 profile。",
    "HERMES_HOME_MODE 环境变量（八进制，如 0701）为 web 服务器遍历设置自定义目录权限。",
    "容器模式：在 HERMES_HOME 中放置 .container-mode，主机 CLI 自动 exec 进入容器。",
    "Ctrl+C 有 5 个优先级层级：取消录音 → 取消提示 → 取消选择器 → 打断代理 → 退出。",
    "代理运行期间的每次打断都带时间戳记录到 ~/.hermes/interrupt_debug.log。",
    "BROWSER_CDP_URL 将浏览器工具连接到任意运行的 Chromium 系浏览器 — 接受 WebSocket、HTTP 或 host:port。",
    "BROWSERBASE_ADVANCED_STEALTH=true 启用带自定义 Chromium 的高级反检测（Scale 计划）。",
    "CLI 在窄于 80 列的终端自动切换紧凑模式。",
    "快速命令支持两种类型：exec（直接运行 shell 命令）和 alias（重定向到另一命令）。",
    "按任务委派模型：config 中的 delegation.model 和 delegation.provider 将子代理路由到更便宜的模型。",
    "delegation.reasoning_effort 独立控制子代理的思考深度。",
    "config.yaml 中的 display.platforms 支持按平台显示覆盖：{telegram: {tool_progress: all}}。",
    "config 中的 human_delay.mode 模拟人类打字速度 — 可配置 min_ms/max_ms 范围。",
    "配置版本迁移在加载时自动运行 — 新配置键无需手动干预即出现。",
    "GPT 和 Codex 模型获得关于工具纪律和强制工具使用的特殊系统提示指导。",
    "Gemini 模型获得针对绝对路径、并行工具调用和非交互命令的定制指令。",
    "config.yaml 中的 context.engine 可设为插件名，使用替代上下文管理策略。",
    "超过 15,000 字符的浏览器页面快照被截断或自动总结；完整快照保存到 cache/web 供 read_file 分页。",
    "压缩器做廉价预扫：超过 200 字符的工具输出在 LLM 运行前被替换为占位符。",
    "压缩失败时，后续尝试暂停 10 分钟以避免狂打 API。",
    "长危险命令（>70 字符）在批准提示中提供 'view' 选项先查看全文。",
    "音频电平可视化在录音期间按麦克风 RMS 电平显示 ▁▂▃▄▅▆▇ 条。",
    "配置名不能与现有 PATH 二进制冲突 — 'hermes profile create ls' 会被拒绝。",
    "hermes profile create backup --clone-all 复制一切（config、密钥、SOUL.md、记忆、技能、会话）。",
    "语音录音键可通过 config.yaml 中的 voice.record_key 配置 — 不只是 Ctrl+B。",
    ".cursorrules 和 .cursor/rules/*.mdc 文件自动检测并作为项目上下文加载。",
    "上下文文件支持 10+ 提示注入模式检测 — 隐形 Unicode、'ignore instructions'、窃取尝试。",
    "GPT-5 和 Codex 在消息格式中使用 'developer' 角色而非 'system'。",
    "按任务辅助覆盖：config.yaml 中的 auxiliary.vision.provider、auxiliary.compression.model 等。",
    "辅助客户端将 'main' 视为提供方别名 — 解析到你的实际主提供方 + 模型。",
    "hermes claw migrate --dry-run 预览 OpenClaw 迁移而不写任何东西。",
    "带引号或转义空格粘贴的文件路径自动处理 — 无需手动清理。",
    "斜杠命令从不触发大粘贴折叠 — 带大参数的 /command 正常工作。",
    "打断模式下，代理执行期间输入的斜杠命令绕过打断逻辑立即运行。",
    "HERMES_DEV=1 绕过容器模式检测以进行本地开发。",
    "每个 MCP 服务器有自己的工具集（mcp-servername），可通过 hermes tools 独立切换。",
    "config 中的 MCP ${ENV_VAR} 占位符在服务器启动时解析 — 包括来自 ~/.hermes/.env 的变量。",
    "来自可信仓库（NousResearch）的技能获得 'trusted' 安全级别；社区技能获得额外扫描。",
    "~/.hermes/skills/.hub/quarantine/ 的技能隔离区存放待安全审查的技能。",

    # --- 高级斜杠命令 ---
    '/steer <提示> 在下一个工具调用后注入备注 — 不打断即可中途微调方向。',
    '/goal <文本> 设置常驻 Ralph 循环目标 — Hermes 自动一轮接一轮继续，直到评审说完成。',
    '/snapshot create [标签] 保存 Hermes 配置的完整状态快照；/snapshot restore <id> 之后还原。',
    '/copy [N] 将最后一条助手回复复制到剪贴板，或带数字复制倒数第 N 条。',
    '/redraw 强制完整 UI 重绘，修复 tmux 调整大小或鼠标选择后的终端漂移。',
    '/agents（别名 /tasks）显示当前会话中的活跃代理和运行中的后台任务。',
    '/footer 在最终回复上切换网关页脚，显示模型、上下文使用率和 cwd。',
    '/busy queue|steer|interrupt 控制 Hermes 工作时按 Enter 的行为。',
    '/topic 在 Telegram 私聊中启用用户管理的多会话主题模式 — /topic <id> 内联恢复历史会话。',
    '/approve session|always 以你选择的信任范围运行待处理的危险命令；/deny 拒绝。',
    '/restart 排空活跃运行后优雅重启网关，恢复后通知请求者。',
    '/kanban boards switch <slug> 从聊天内切换活动多项目看板。',
    '/reload 将 ~/.hermes/.env 重新加载进运行中的会话 — 无需重启即可获取新 API 密钥。',

    # --- Cron（no-agent 与脚本）---
    'cronjob 的 no_agent=True 按计划运行脚本并直接发送其 stdout — 零令牌、零 LLM。',
    'Cron 脚本 stdout 为空意味着静默执行 — 不投递任何内容，非常适合阈值看门狗。',
    'HERMES_CRON_MAX_PARALLEL（默认 4）限制每次 tick 运行的定时任务数，避免突发打爆你的密钥。',

    # --- 网关钩子 ---
    '网关钩子位于 ~/.hermes/hooks/<name>/，含 HOOK.yaml + handler.py — handler 必须命名为 `handle`。',
    '钩子事件包括 gateway:startup、session:start、agent:step 和 command:* 通配订阅。',
    '放置 ~/.hermes/BOOT.md 检查清单，gateway:startup 钩子每次启动时作为一次性代理运行它。',

    # --- 策展人（Curator）---
    'hermes curator run --dry-run 预览策展人会归档或合并什么，不做任何变更。',
    'hermes curator pin <skill> 将技能硬围栏，防止自动归档和 agent 的 skill_manage 工具。',
    'hermes curator rollback 从运行前快照恢复技能 — 备份位于 skills/.curator_backups/。',

    # --- 凭据池与路由 ---
    'hermes auth reset <provider> 清除凭据池上的所有冷却和耗尽标志。',
    'credential_pool_strategies.<provider>: round_robin 均匀轮换密钥，而非默认的 fill_first。',
    '每工具 use_gateway: true 将 web、image、tts 或 browser 路由到你的 Nous 订阅 — 无需额外密钥。',
    'provider_routing.data_collection: deny 在 OpenRouter 上排除存储数据的提供方。',
    'provider_routing.require_parameters: true 只路由到支持你请求中每个参数的提供方。',

    # --- TUI 与面板 ---
    'HERMES_TUI_RESUME=1 启动时自动重新附加最近的 TUI 会话 — SSH 断开后很方便。',
    'HERMES_TUI_THEME=light|dark|<hex> 在未设置 COLORFGBG 的终端上强制 TUI 主题。',
    'TUI 中 Ctrl+G 或 Ctrl+X Ctrl+E 在 $EDITOR 中打开输入缓冲区，适合长的多行提示。',
    'TUI 内联渲染 LaTeX — $E=mc^2$ 变成 Unicode 数学而非原始 TeX。',
    'hermes dashboard 在 127.0.0.1:9119 启动本地 web UI — 零数据离开 localhost。',
    'hermes dashboard 通过 xterm.js 和 WebSocket PTY 在浏览器中嵌入完整 Hermes TUI。',
    '在 ~/.hermes/dashboard-themes/ 放置含两个调色板颜色的 YAML，即可重皮肤整个面板。',
    '面板插件即插即用：manifest.json + JS bundle 放在 ~/.hermes/dashboard-plugins/ — 无需 npm 构建。',
    '面板主题中的 layoutVariant: cockpit 添加 260px 左栏，插件可通过侧边栏槽位填充。',

    # --- 环境变量与配置门控 ---
    'display.tool_progress_command: true 在消息平台暴露 /verbose；默认仅 CLI 可用。',
    'HERMES_BACKGROUND_NOTIFICATIONS=result 只在后台任务完成时提醒（vs all/error/off）。',
    'HERMES_WRITE_SAFE_ROOT 将 write_file/patch 限制在目录前缀；多路径用 os.pathsep（: 或 ;）分隔。',
    'HERMES_IGNORE_RULES 跳过 AGENTS.md、SOUL.md、.cursorrules、记忆和预加载技能的自动注入。',
    'HERMES_ACCEPT_HOOKS 无需 TTY 提示自动批准 config.yaml 中声明的未见 shell 钩子。',
    'auxiliary.goal_judge.model 将 /goal 评审路由到便宜快速模型，让循环成本接近零。',
    '检查点跳过超过 50,000 个文件的目录，避免巨型 monorepo 上的慢速 git 操作。',

    # --- TTS ---
    'tts.provider: piper 在 CPU 上运行 44 语言本地 TTS — 语音自动下载到 ~/.hermes/cache/piper-voices/。',
    'tts.providers.<name>.type: command 用 {input_path} 和 {output_path} 占位符接任意 CLI TTS 引擎。',

    # --- API 服务器与代理 ---
    'API_SERVER_ENABLED=true 为 Open WebUI 和 LibreChat 运行与网关并行的 OpenAI 兼容端点。',
    'GATEWAY_PROXY_URL 运行拆分部署：平台 I/O 本地处理，代理工作委托远程 API 服务器。',

    # --- 平台特定 ---
    'MATRIX_DEVICE_ID 固定稳定的 E2EE 设备 ID — 缺省时密钥每次启动轮换，历史解密失效。',
    'TELEGRAM_WEBHOOK_URL 设置时必须有 TELEGRAM_WEBHOOK_SECRET — 用 openssl rand -hex 32 生成。',

    # --- 批处理 ---
    'batch_runner.py --resume content-matches 按文本匹配已完成提示，数据重排不会重跑已完成的活。',

    # --- 冷门斜杠命令 ---
    '/new 就地开始新会话（别名 /reset）— 新会话 ID、干净历史、CLI 保持打开。',
    '/clear 清空终端屏幕并开始新会话 — 一个快捷键完成视觉重置。',
    '/history 不离开 CLI 内嵌打印当前对话 — 适合快速重读。',
    '/save 不结束会话将当前对话写入磁盘。',
    '/status 一览会话信息：ID、标题、模型、令牌用量和已用时间。',
    '/image <path> 附加本地图片文件用于下一条提示，无需粘贴或拖放。',
    '/platforms 在聊天内直接显示网关和消息平台的连接状态。',
    '/commands 分页显示完整斜杠命令 + 已安装技能列表 — 无 Tab 补全的平台很有用。',
    '/toolsets 列出每个可用工具集，让你知道 -t/--toolsets 接受什么。',
    '/voice tts 切换纯 TTS 模式 — 代理大声回复，但你仍输入提示。',
    '/reload-skills 重新扫描 ~/.hermes/skills/，无需重启会话即可加载新技能。',
    '/indicator kaomoji|emoji|unicode|ascii 选择代理运行期间 TUI 忙碌指示器样式。',
    '/debug 上传支持包（系统信息 + 日志）并返回可分享链接 — 聊天中也可用。',

    # --- CLI 子命令与标志 ---
    'hermes -z "<prompt>" 是最纯粹的一次性：stdout 只给最终答案，没有其他 — 适合管道到脚本。',
    'hermes chat --pass-session-id 将会话 ID 注入系统提示，让代理能自引用。',
    'hermes chat --image path/to/pic.png 附加本地图片到单次 -q 查询，无需单独上传步骤。',
    'hermes chat --ignore-user-config 跳过活动用户配置 — 可复现的 bug 报告和 CI 运行。',
    'hermes chat --source tool 标记程序化聊天，避免弄乱 hermes sessions list。',
    'hermes dump --show-keys 包含脱敏的 API 密钥指纹，用于更深入的支持调试。',
    'hermes sessions rename <ID> "new title" 重命名任意历史会话；hermes sessions delete <ID> 删除一个。',
    'hermes import 恢复完整 Hermes 备份 zip；会话 JSON/JSONL 导出从面板 Sessions 页导入。',
    'hermes fallback 交互式管理 fallback_model 链 — 无需手改 config.yaml。',
    'hermes pairing 轮换 DM 配对令牌 — 轮换后第一个发消息的人获得机器人访问权。',
    'hermes setup 引导首次用户完成提供方、密钥和平台接线的一次性交互流程。',
    'hermes status --deep 跨每个组件运行完整健康扫描；普通 hermes status 是快速视图。',

    # --- 代理行为环境变量 ---
    'HERMES_AGENT_TIMEOUT=0 为运行中的代理禁用网关空闲击杀 — 适合长时间研究运行。',
    'HERMES_ENABLE_PROJECT_PLUGINS=1 自动加载 ./.hermes/plugins/ 的仓库本地插件 — 按设计信任门控。',
    'HERMES_DISABLE_FILE_STATE_GUARD=1 关闭 patch 和 write_file 上的"文件自读取后已更改"守卫。',
    'HERMES_ALLOW_PRIVATE_URLS=true 让 web 工具命中 localhost 和私有网络 — 网关模式下默认关闭。',
    'HERMES_OPTIONAL_SKILLS=name1,name2 首次运行按配置自动安装额外可选目录技能。',
    'HERMES_BUNDLED_SKILLS 指向自定义捆绑技能树 — Homebrew 和 Nix 打包使用。',
    'HERMES_DUMP_REQUEST_STDOUT=1 将每次 API 请求负载转储到 stdout 而非日志文件。',
    'HERMES_OAUTH_TRACE=1 记录脱敏的 OAuth 令牌交换和刷新尝试，用于调试提供方认证。',
    'HERMES_STREAM_RETRIES（默认 3）控制瞬时网络错误时流中断重连尝试次数。',

    # --- 网关行为环境变量 ---
    'HERMES_GATEWAY_BUSY_ACK_ENABLED=false 静默用户给忙碌代理发消息时的 ⚡/⏳/⏩ 确认消息。',
    'HERMES_AGENT_NOTIFY_INTERVAL（默认 180s）设置长轮次期间网关进度提醒频率。',
    'HERMES_RESTART_DRAIN_TIMEOUT（默认 900s）限制 /restart 强制前等待进行中运行的时间。',
    'HERMES_CHECKPOINT_TIMEOUT（默认 30s）限制文件系统检查点创建 — 巨型 monorepo 上请调高。',

    # --- 辅助任务与图像生成 ---
    'config.yaml 中的 image_gen.model 选择 FAL 模型：flux-2/klein、gpt-image-2、nano-banana-pro 等。',
    'image_gen.provider 经由插件（OpenAI Images、Codex、FAL）路由图像生成，而非默认。',
    'AUXILIARY_VISION_BASE_URL + AUXILIARY_VISION_API_KEY 将视觉分析指向任意 OpenAI 兼容端点。',

    # --- 安全 ---
    'security.tirith_fail_open: false 使 tirith 扫描器自身出错时 Hermes 阻断命令。',
    'TIRITH_FAIL_OPEN 环境变量覆盖 tirith_fail_open 配置 — 无需编辑 config.yaml 的快速开关。',

    # --- 会话与来源标签 ---
    '默认 hermes sessions list 排除 --source tool 的聊天 — 显式设置 --source 才能看到。',
    '会话 ID 带时间戳前缀（20250305_091523_abcd），在 ls 和 jq 中天然排序。',

    # --- 杂项 ---
    'API_SERVER_MODEL_NAME 自定义 /v1/models 上的模型名 — 多配置 Open WebUI 部署必需。',
    '面板插件从 /dashboard-plugins/<name>/ 提供 — 文件放入 ~/.hermes/dashboard-plugins/。',
]

def get_random_tip(exclude_recent: int = 0) -> str:
    """Return a random tip string in the active language.

    Args:
        exclude_recent: not used currently; reserved for future
            deduplication across sessions.
    """
    lang = get_language()
    corpus = TIPS_ZH if lang == "zh" else TIPS
    return random.choice(corpus)

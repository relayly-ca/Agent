SUBAGENTS_SRC ?= /tmp/claude-code-sub-agents
SUBAGENTS_REPO := https://github.com/lst97/claude-code-sub-agents

# Skills written by hand rather than converted from upstream. `regen --clean`
# wipes skills/ wholesale, so these are stashed across it and restored after.
HANDWRITTEN := skills/autonomous-ai-agents/agent-org-chart \
               skills/research/notebook-librarian \
               skills/note-taking/vault-scribe

.PHONY: help install uninstall roster convert regen check clean

help:
	@echo "install    link skills into \$$HERMES_HOME/skills (default ~/.hermes)"
	@echo "uninstall  remove those links"
	@echo "roster     regenerate ROSTER.md + roster.json from skills/"
	@echo "convert    re-convert upstream subagents (SUBAGENTS_SRC=<path>)"
	@echo "regen      fetch upstream, convert, rebuild roster"
	@echo "check      validate every SKILL.md parses and is well-formed"

install:
	./install.sh

uninstall:
	./install.sh --uninstall

roster:
	python3 tools/build_roster.py

convert:
	python3 tools/convert_subagents.py --source $(SUBAGENTS_SRC)
	python3 tools/build_roster.py

# --clean wipes skills/, so restore the hand-written skills afterwards.
regen:
	rm -rf $(SUBAGENTS_SRC)
	git clone --depth 1 $(SUBAGENTS_REPO) $(SUBAGENTS_SRC)
	git stash push -- $(HANDWRITTEN) 2>/dev/null || true
	python3 tools/convert_subagents.py --source $(SUBAGENTS_SRC) --clean
	git checkout -- $(HANDWRITTEN) 2>/dev/null || \
		git stash pop 2>/dev/null || true
	python3 tools/build_roster.py

check:
	@python3 tools/check_skills.py

clean:
	rm -rf $(SUBAGENTS_SRC)

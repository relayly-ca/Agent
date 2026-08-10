SUBAGENTS_SRC ?= /tmp/claude-code-sub-agents
SUBAGENTS_REPO := https://github.com/lst97/claude-code-sub-agents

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

# --clean removes only generated skills; hand-written ones are preserved.
regen:
	rm -rf $(SUBAGENTS_SRC)
	git clone --depth 1 $(SUBAGENTS_REPO) $(SUBAGENTS_SRC)
	python3 tools/convert_subagents.py --source $(SUBAGENTS_SRC) --clean
	python3 tools/build_roster.py

check:
	@python3 tools/check_skills.py

clean:
	rm -rf $(SUBAGENTS_SRC)

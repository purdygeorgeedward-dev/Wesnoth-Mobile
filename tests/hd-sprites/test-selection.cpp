/*
	Copyright (C) 2026 by the Wesnoth Mobile contributors
	SPDX-License-Identifier: GPL-2.0-or-later
*/
#include "units/hd_sprite.hpp"

#include <cassert>
#include <string>
#include <vector>

struct size { int x, y; };
struct locator {
	std::string path, mods;
	const std::string& get_filename() const { return path; }
	locator clone(const char* modifier) const { return {path, mods + modifier}; }
};
struct texture {
	size raw{}, draw{};
	explicit operator bool() const { return raw.x != 0; }
	size get_raw_size() const { return raw; }
	void set_draw_size(size logical) { draw = logical; }
};

int main()
{
	using namespace unit_hd_sprite;
	assert(enabled(nullptr) && enabled("1") && !enabled("0"));
	assert(eligible("units/human-loyalists/spearman.png", 72, 72));
	assert(eligible("units/human-loyalists/spearman-attack-n-8.png", 70, 74));
	assert(!eligible("units/human-loyalists/spearman-draft/foo.png", 72, 72));
	assert(!eligible("units/human-loyalists/spearman.png", 144, 144));
	assert(!eligible("units/human-loyalists/spearman.png", 0, 72));
	assert(!eligible("units/goblins/spearman.png", 72, 72));
	assert(!eligible("projectiles/spear-ne.png", 72, 72));
	assert(!eligible("portraits/humans/spearman.webp", 72, 72));
	assert(!eligible("items/spearman.png", 72, 72));

	const locator original{"units/human-loyalists/spearman-attack-ne-3.png",
		"~BLIT(units/human-loyalists/spearman-swoosh-ne.png)~TC(2,magenta)"};
	const size logical{70, 74};
	std::vector<std::string> requests;
	bool broken_tint = false, bad_main_size = false;
	const auto loader = [&](const locator& loc) -> texture {
		requests.push_back(loc.mods);
		const bool hd = loc.mods.find(scale_mod) != std::string::npos;
		if(hd && broken_tint && loc.mods.find(white_mod) != std::string::npos) {
			return {};
		}
		const size s = hd ? size{logical.x * (bad_main_size ? 1 : 2), logical.y * 2} : logical;
		return {s, s};
	};

	auto [main, wash] = load(original, logical, true, true, loader);
	assert(requests.size() == 2 && requests[0] == original.mods + scale_mod
		&& requests[1] == original.mods + scale_mod + white_mod);
	assert(main.raw.x == 140 && main.raw.y == 148 && main.draw.x == 70 && main.draw.y == 74);
	assert(wash.raw.x == 140 && wash.raw.y == 148 && wash.draw.x == 70 && wash.draw.y == 74);

	requests.clear();
	auto [without_tint, no_wash] = load(original, logical, true, false, loader);
	assert(requests.size() == 1 && without_tint.raw.x == 140 && !no_wash);

	requests.clear();
	auto [off, off_wash] = load(original, logical, false, true, loader);
	assert(requests.size() == 2 && off.raw.x == 70 && off_wash.raw.x == 70);

	requests.clear();
	broken_tint = true;
	auto [fallback, fallback_wash] = load(original, logical, true, true, loader);
	assert(requests.size() == 4 && fallback.raw.x == 70 && fallback_wash.raw.x == 70);

	requests.clear();
	bad_main_size = true;
	auto [bad_size_fallback, empty] = load(original, logical, true, false, loader);
	assert(requests.size() == 2 && bad_size_fallback.raw.x == 70 && !empty);
}

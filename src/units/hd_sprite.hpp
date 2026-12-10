/*
	Copyright (C) 2026 by the Wesnoth Mobile contributors
	SPDX-License-Identifier: GPL-2.0-or-later
*/

#pragma once

#include <string_view>
#include <utility>

namespace unit_hd_sprite
{
inline constexpr int scale = 2;
inline constexpr char scale_mod[] = "~XBRZ(2,lowmem)";
inline constexpr char white_mod[] = "~CHAN(255, 255, 255, alpha)";

inline bool enabled(const char* setting)
{
	// Enabled only by including this experimental branch; desktop drivers can
	// turn it off for an A/B comparison without editing any game data.
	return !setting || std::string_view(setting) != "0";
}

inline bool eligible(std::string_view path, int w, int h)
{
	constexpr std::string_view prefix = "units/human-loyalists/spearman";
	if(path.substr(0, prefix.size()) != prefix || w <= 0 || h <= 0 || w > 80 || h > 80) {
		return false;
	}
	const auto tail = path.substr(prefix.size());
	return tail == ".png" || (tail.size() > 5 && tail.front() == '-'
		&& tail.find('/') == std::string_view::npos && tail.substr(tail.size() - 4) == ".png");
}

// Keep the main and tint textures on the same alpha silhouette. If either
// enhanced texture cannot be created, fall back to the native pair.
template<class Locator, class Size, class Loader>
auto load(const Locator& locator, const Size& logical, bool hd_enabled, bool tint, Loader loader)
{
	using texture_type = decltype(loader(locator));
	if(hd_enabled && eligible(locator.get_filename(), logical.x, logical.y)) {
		const auto hd_locator = locator.clone(scale_mod);
		auto main = loader(hd_locator);
		auto wash = tint && main ? loader(hd_locator.clone(white_mod)) : texture_type{};
		const auto correct_size = [&](const auto& tex) {
			if(!tex) {
				return false;
			}
			const auto raw = tex.get_raw_size();
			return raw.x == logical.x * scale && raw.y == logical.y * scale;
		};
		if(correct_size(main) && (!tint || correct_size(wash))) {
			// texture::set_src maps logical clips to the larger backing texture.
			main.set_draw_size(logical);
			if(wash) {
				wash.set_draw_size(logical);
			}
			return std::make_pair(std::move(main), std::move(wash));
		}
	}
	return std::make_pair(loader(locator), tint ? loader(locator.clone(white_mod)) : texture_type{});
}
} // namespace unit_hd_sprite

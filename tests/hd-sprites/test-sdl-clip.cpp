/*
	Copyright (C) 2026 by the Wesnoth Mobile contributors
	SPDX-License-Identifier: GPL-2.0-or-later
*/
#include "sdl/texture.hpp"
#include "units/hd_sprite.hpp"

#include <cassert>
#include <string>
#include <SDL3/SDL.h>

struct locator {
	std::string mods;
	const char* get_filename() const { return "units/human-loyalists/spearman-attack-n-8.png"; }
	locator clone(const char* mod) const { return {mods + mod}; }
};

int main()
{
	assert(SDL_Init(0));
	auto* surface = SDL_CreateSurface(160, 160, SDL_PIXELFORMAT_ARGB8888);
	assert(surface);
	auto* renderer = SDL_CreateSoftwareRenderer(surface);
	assert(renderer);

	{
		const point logical{70, 74};
		const auto loader = [&](const locator& l) {
			const int scale = l.mods.find(unit_hd_sprite::scale_mod) != std::string::npos ? 2 : 1;
			return texture(SDL_CreateTexture(renderer, SDL_PIXELFORMAT_ARGB8888,
				SDL_TEXTUREACCESS_STATIC, logical.x * scale, logical.y * scale));
		};
		for(bool enabled : {false, true}) {
			auto [main, wash] = unit_hd_sprite::load(locator{}, logical, enabled, true, loader);
			const int factor = enabled ? 2 : 1;
			for(auto* tex : {&main, &wash}) {
				assert(*tex);
				assert(tex->get_raw_size().x == 70 * factor && tex->get_raw_size().y == 74 * factor);
				assert(tex->w() == 70 && tex->h() == 74);
				tex->set_src({0, 0, 70, 47});
				const auto* rect = tex->src();
				assert(rect && rect->w == 70 * factor && rect->h == 47 * factor);
				const SDL_FRect src{0, 0, float(rect->w), float(rect->h)};
				const SDL_FRect dest{19, 21, 70, 47};
				assert(SDL_RenderTextureRotated(renderer, tex->get(), &src, &dest,
					0.0, nullptr, SDL_FLIP_HORIZONTAL));
			}
		}
	}
	SDL_DestroyRenderer(renderer);
	SDL_DestroySurface(surface);
	SDL_Quit();
}

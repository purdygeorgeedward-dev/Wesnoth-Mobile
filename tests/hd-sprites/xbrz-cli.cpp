/*
	Copyright (C) 2026 by the Wesnoth Mobile contributors
	SPDX-License-Identifier: GPL-2.0-or-later
*/
#include "xbrz.hpp"

#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>

int main(int argc, char** argv)
{
	if(argc != 4) {
		return 1;
	}
	const int w = std::atoi(argv[1]);
	const int h = std::atoi(argv[2]);
	const int factor = std::atoi(argv[3]);
	if(w < 1 || h < 1 || w > 1024 || h > 1024 || factor < 2 || factor > 4) {
		return 2;
	}

	std::vector<std::uint32_t> input(w * h), output(w * h * factor * factor);
	if(!std::cin.read(reinterpret_cast<char*>(input.data()), input.size() * sizeof(input[0]))) {
		return 3;
	}
	xbrz::scale(factor, input.data(), output.data(), w, h, xbrz::ColorFormat::ARGB_UNBUFFERED);
	std::cout.write(reinterpret_cast<const char*>(output.data()), output.size() * sizeof(output[0]));
	return std::cout ? 0 : 4;
}

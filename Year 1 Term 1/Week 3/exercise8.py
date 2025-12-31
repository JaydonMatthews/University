palette = ["Red", "Green", "Blue", "Yellow", "Purple"]
palette.remove("Yellow")
palette.append("Black")
print("Updated palette:", palette)

locked_palette = tuple(palette)
print("Tuple palette:", palette)

extra_colours = ("Grey", "Pink", "Cyan")
full_palette = locked_palette + extra_colours
print("Full palette:", full_palette)

editable_palette = list(full_palette)
editable_palette.append("Brown")
print("Editable palette:", editable_palette)

unique_colours = set(editable_palette)
theme_colours = {"Red", "Yellow", "Magenta", "Grey"}
shared_colours = unique_colours & theme_colours
print("Shared colours:", shared_colours)
from PIL import Image, ImageDraw, ImageFont


def get_font(font_size):
    possible_fonts = [
        "arial.ttf",
        "Arial.ttf",
        "C:/Windows/Fonts/arial.ttf"
    ]

    for font_path in possible_fonts:
        try:
            return ImageFont.truetype(font_path, font_size)
        except:
            pass

    return ImageFont.load_default()


def calculate_position(position, img_width, img_height, text_width, text_height):
    margin = 20

    positions = {
        "top-left": (margin, margin),
        "top-center": ((img_width - text_width) // 2, margin),
        "top-right": (img_width - text_width - margin, margin),
        "center": ((img_width - text_width) // 2, (img_height - text_height) // 2),
        "bottom-left": (margin, img_height - text_height - margin),
        "bottom-center": ((img_width - text_width) // 2, img_height - text_height - margin),
        "bottom-right": (img_width - text_width - margin, img_height - text_height - margin),
    }

    return positions.get(position, (margin, margin))


def add_visible_watermark(input_path, output_path, text, font_size=30, position="bottom-right", repeat=False):
    img = Image.open(input_path).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(overlay)

    font = get_font(font_size)
    img_width, img_height = img.size

    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    if repeat:
        step_x = text_width + 40
        step_y = text_height + 40

        for y in range(20, img_height, step_y):
            for x in range(20, img_width, step_x):
                draw.text((x, y), text, font=font, fill=(255, 0, 0, 110))
    else:
        x, y = calculate_position(position, img_width, img_height, text_width, text_height)

        draw.rectangle(
            (x - 8, y - 8, x + text_width + 8, y + text_height + 8),
            fill=(0, 0, 0, 110)
        )
        draw.text((x, y), text, font=font, fill=(255, 0, 0, 255))

    watermarked = Image.alpha_composite(img, overlay)
    watermarked = watermarked.convert("RGB")
    watermarked.save(output_path)
from PIL import Image, ImageDraw, ImageFont


def add_visible_watermark(input_path, output_path, text):
    img = Image.open(input_path).convert("RGBA")
    overlay = Image.new("RGBA", img.size, (255, 255, 255, 0))
    draw = ImageDraw.Draw(overlay)

    img_width, img_height = img.size

    font_size = max(20, img_width // 15)

    font = None
    possible_fonts = [
        "arial.ttf",
        "Arial.ttf",
        "C:/Windows/Fonts/arial.ttf"
    ]

    for font_path in possible_fonts:
        try:
            font = ImageFont.truetype(font_path, font_size)
            break
        except:
            pass

    if font is None:
        font = ImageFont.load_default()

    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    x = img_width - text_width - 20
    y = img_height - text_height - 20

    if x < 10:
        x = 10
    if y < 10:
        y = 10

    draw.rectangle(
        (x - 10, y - 10, x + text_width + 10, y + text_height + 10),
        fill=(0, 0, 0, 120)
    )

    draw.text((x, y), text, font=font, fill=(255, 0, 0, 255))

    watermarked = Image.alpha_composite(img, overlay)
    watermarked = watermarked.convert("RGB")
    watermarked.save(output_path)
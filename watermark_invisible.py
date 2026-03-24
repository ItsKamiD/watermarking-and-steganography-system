from PIL import Image


def hide_image_in_image(base_image_path, watermark_image_path, output_path):
    base_img = Image.open(base_image_path).convert("RGB")
    watermark_img = Image.open(watermark_image_path).convert("RGB")

    width, height = base_img.size
    watermark_img = watermark_img.resize((width, height))

    base_pixels = base_img.load()
    watermark_pixels = watermark_img.load()

    result_img = Image.new("RGB", (width, height))
    result_pixels = result_img.load()

    for y in range(height):
        for x in range(width):
            br, bg, bb = base_pixels[x, y]
            wr, wg, wb = watermark_pixels[x, y]

            new_r = (br & 0b11111000) | (wr >> 5)
            new_g = (bg & 0b11111000) | (wg >> 5)
            new_b = (bb & 0b11111000) | (wb >> 5)

            result_pixels[x, y] = (new_r, new_g, new_b)

    result_img.save(output_path)


def extract_hidden_image(stego_image_path, output_path):
    stego_img = Image.open(stego_image_path).convert("RGB")

    width, height = stego_img.size
    stego_pixels = stego_img.load()

    extracted_img = Image.new("RGB", (width, height))
    extracted_pixels = extracted_img.load()

    for y in range(height):
        for x in range(width):
            r, g, b = stego_pixels[x, y]

            extracted_r = ((r & 0b111) * 255) // 7
            extracted_g = ((g & 0b111) * 255) // 7
            extracted_b = ((b & 0b111) * 255) // 7

            extracted_pixels[x, y] = (extracted_r, extracted_g, extracted_b)

    extracted_img.save(output_path)
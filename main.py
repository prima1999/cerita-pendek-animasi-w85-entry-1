import os

STORY = [
    "Di sawah yang tak pernah melihat laut, Kakek Ranu menjaga mercusuar bambu berkaca botol kecap.",
    "Tiap malam ia memutar lampu minyak, memandu kapal-kapal awan yang tersesat di atas desa.",
    "Kapal itu berlayar tanpa suara; layarnya robek oleh petir, jangkarnya tersangkut di kelapa.",
    "Suatu malam kapal terkecil turun hingga haluannya menyentuh lumpur depan rumah Ranu.",
    "Di geladaknya, anak berkaki lumpur memeluk koper kayu yang bergetar seperti jantung.",
    "'Tolong,' katanya, 'aku mengantar musim hujan pulang sebelum sawah kakekku retak.'",
    "Ranu membuka koper: awan hitam kecil menangis, takut turun ke tanah kering yang marah pada langit.",
    "Ia naik, memadamkan lampu mercusuar, dan berteriak, 'Turunlah, Nak. Kami tak menyalahkanmu.'",
    "Anak itu membuka koper lebar-lebar; hujan pertama jatuh seperti ribuan jarum perak.",
    "Sawah berdenting hijau, kapal awan naik lagi, tangan kecil melambai dari buritan.",
    "Ranu menari di lumpur. Sejak itu mercusuarnya menyambut hujan yang berani pulang.",
]


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    text = " ".join(STORY) + "\n"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

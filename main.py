# Cerita Pendek Terbaik untuk Animasi: satu cerita utuh, maksimal
# 1000 karakter, ditulis untuk divisualisasikan.
#
# Kriteria juri: cerita lengkap dengan tokoh, peristiwa, dan akhir
# yang mengena; orisinal; emosi yang lahir dari kejadian, bukan
# diumumkan; adegan konkret yang bisa digambar adegan demi adegan;
# tokoh yang hidup dan menginginkan sesuatu. Cerita ini: Pak Tua
# Rafi melipat surat terakhirnya - surat yang 40 tahun tak pernah
# terkirim untuk putrinya - menjadi perahu kertas, dan aliran
# selokan membawanya pulang.
import os

ENTRY = (
    "Pak Tua Rafi melipat surat terakhirnya menjadi perahu kertas. Empat puluh tahun ia "
    "menulis surat untuk putrinya di seberang kota, dan tak satu pun terkirim. Pagi itu "
    "tangannya gemetar, tetapi lipatannya rapi. Ia meletakkan perahu itu di aliran selokan "
    "depan rumah, dan air membawanya pergi. Perahu itu berlayar melewati pasar, menghindari "
    "sandal raksasa, bersembunyi dari paruh bebek, dan menembus hujan yang mulai menghapus "
    "tinta di lambungnya. Kata-kata di surat itu luntur menjadi garis biru di belakang "
    "perahu, seperti jalan pulang. Di ujung selokan, sepasang sepatu kecil berhenti. Seorang "
    "anak memungut perahu yang hampir karam itu dan membacanya dengan suara keras kepada "
    "ibunya yang berdiri di pintu. Sang ibu menutup mulutnya, lalu berlari menembus hujan - "
    "ke arah rumah Pak Tua Rafi."
)

LIMIT = 1000


def build_text():
    text = ENTRY
    if len(text) > LIMIT:
        cut = text[:LIMIT]
        last_stop = cut.rfind(".")
        if last_stop > 0:
            text = cut[:last_stop + 1]
        else:
            text = cut.rstrip()
            if " " in text:
                text = text[:text.rfind(" ")].rstrip(",;:") + "."
    return text


def main():
    text = build_text()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

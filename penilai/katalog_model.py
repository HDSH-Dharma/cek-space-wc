import anthropic


class KatalogModel:
    """Daftar model yang bisa melihat foto, diambil langsung dari API."""

    def __init__(self, klien: anthropic.Anthropic):
        self._klien = klien

    def daftar(self) -> dict[str, str]:
        """Nama tampilan ke kode model. Keluarga yang diuji di penelitian ditaruh paling depan."""
        cocok = [model for model in self._klien.models.list() if self._bisa_dipakai(model)]
        cocok.sort(key=lambda model: 'opus' not in model.id)
        return {model.display_name: model.id for model in cocok}

    @staticmethod
    def _bisa_dipakai(model) -> bool:
        kemampuan = model.capabilities
        return bool(kemampuan and kemampuan.image_input.supported
                    and kemampuan.structured_outputs.supported and kemampuan.effort.supported)

"""CLIPSeg en CPU. Convierte la foto y la frase en una puntuación por píxel."""

import torch
from torch.nn.functional import interpolate
from transformers import CLIPSegForImageSegmentation, CLIPSegProcessor

MODELO = 'CIDAS/clipseg-rd64-refined'


class Modelo:
    def __init__(self):
        self.preparar = CLIPSegProcessor.from_pretrained(MODELO, use_fast=False)
        self.red = CLIPSegForImageSegmentation.from_pretrained(
            MODELO, use_safetensors=True
        ).eval()

    @torch.inference_mode()
    def puntuar(self, rgb, frase):
        if not frase.strip():
            raise ValueError('La descripción está vacía.')
        alto, ancho = rgb.shape[:2]
        # Una frase y una foto forman una pareja.
        entradas = self.preparar(text=[frase], images=[rgb], return_tensors='pt')
        limite = self.red.config.text_config.max_position_embeddings
        if entradas['input_ids'].shape[-1] > limite:
            raise ValueError('Prueba una frase más corta.')

        # La red devuelve un mapa de valores sin normalizar.
        logits = self.red(**entradas).logits
        # PyTorch pide lote, canal, alto y ancho para interpolar.
        mapa = logits.reshape(1, 1, *logits.shape[-2:])
        grande = interpolate(mapa, size=(alto, ancho), mode='bilinear',
                             align_corners=False)
        return grande[0, 0].sigmoid().cpu().numpy()

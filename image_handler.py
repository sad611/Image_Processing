import numpy as np
from PIL import Image

class ImageHandler:
    def __init__(self, image_path):
        try:
            self.image = Image.open(image_path).convert('RGB')
            self.image_data = np.array(self.image, dtype=np.float64)
            print(f"Imagem '{image_path}' carregada com sucesso.")
        except FileNotFoundError:
            print(f"Erro: O arquivo de imagem em '{image_path}' não foi encontrado.")
            exit()

    def get_image_data(self):
        return self.image_data

    def display_image(self):
        Image.fromarray(np.clip(self.image_data, 0, 255).astype(np.uint8)).show()

    def save_image(self, output_path):
        try:
            processed_image = np.clip(self.image_data, 0, 255)
            Image.fromarray(processed_image.astype(np.uint8)).save(output_path)
            print(f"Imagem salva com sucesso em '{output_path}'.")
        except Exception as e:
            print(f"Erro ao salvar a imagem: {e}")

    def update_image_data(self, new_data):
        self.image_data = new_data
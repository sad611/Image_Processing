import argparse
import numpy as np
from image_handler import ImageHandler
from filter import Filter
from histogram import HistogramOperations

def main():
    parser = argparse.ArgumentParser(description="Processador de Imagens RGB com Correlação 2D e Operações de Histograma.")
    parser.add_argument("image_path")
    parser.add_argument("--filter")
    parser.add_argument("--local_hist", action="store_true")
    parser.add_argument("--global_hist", action="store_true")
    parser.add_argument("--output", default="output.png")
    
    args = parser.parse_args()

    img_handler = ImageHandler(args.image_path)
    original_data = img_handler.get_image_data()

    if args.filter:
        print(f"Aplicando o filtro: {args.filter}")
        filter_op = Filter(args.filter)
        processed_data = filter_op.apply_correlation(original_data)
        if 'sobel' in args.filter:
            print("Aplicando valor absoluto e expansão de histograma para o filtro Sobel.")
            processed_data = np.abs(processed_data)
            hist_op = HistogramOperations()
            processed_data = hist_op.histogram_expansion(processed_data)
        img_handler.update_image_data(processed_data)

    if args.local_hist:
        print("Aplicando equalização e expansão de histograma local.")
        hist_op = HistogramOperations()
        processed_data = hist_op.local_histogram_equalization(original_data, window_size=(3, 3))
        processed_data = hist_op.histogram_expansion(processed_data)
        img_handler.update_image_data(processed_data)
        
    if args.global_hist:
        print("Aplicando equalização global de histograma.")
        hist_op = HistogramOperations()
        processed_data = hist_op.global_histogram_equalization(original_data)
        processed_data = hist_op.histogram_expansion(processed_data)
        img_handler.update_image_data(processed_data)
        
    img_handler.display_image()
    img_handler.save_image(args.output)

if __name__ == "__main__":
    main()
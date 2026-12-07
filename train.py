import argparse
from pathlib import Path
import torch

def parse_arguments():
    parser = argparse.ArgumentParser()
    parser.add_argument('--content_dir' , type=str, default=r'C:\Users\ayush\Desktop\Private\AIML Prime Project\content_data',help='Location of content dataset')
    parser.add_argument('--style_dir', type=str, default=r'C:\Users\ayush\Desktop\Private\AIML Prime Project\style_data',help='Location of style dataset')
    parser.add_argument('--vgg', type=str, default=r'C:\Users\ayush\Desktop\Private\AIML Prime Project\vgg_normalised.pth',
                        help='Location of pre-trained VGG') 
    parser.add_argument('--experiment', type=str, default='experiment1',
                        help='Name of experiment')
    
    return parser.parse_args()
              
def main():
    args = parse_arguments()
    
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    save_dir = Path(__file__).resolve().parent.parent / 'experiments' / args.experiment
    save_dir.mkdir(parents=True, exist_ok=True)
    
    #save Arguments values
    with open(save_dir / 'args.txt', 'w') as args_file:
        for key, value in vars(args).items():
            args_file.write(f"{key}: {value}\n")
            
            

    
if __name__ == "__main__":
    main()
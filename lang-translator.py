from transformers import pipeline
import torch
import gradio as gr
pipe = pipeline("translation", model="facebook/nllb-200-distilled-600M")
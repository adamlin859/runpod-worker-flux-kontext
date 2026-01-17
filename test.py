import base64
import requests

ENDPOINT_ID = "ENDPOINT_ID"
API_KEY = "API_KEY"

url = f"https://api.runpod.ai/v2/{ENDPOINT_ID}/runsync"
headers = {
    "Content-Type": "application/json",
    "Authorization": f"Bearer {API_KEY}",
}

# 1) base64-encode an image file
with open("10.jpg", "rb") as f:
    b64 = base64.b64encode(f.read()).decode("utf-8")

data_uri = f"data:image/png;base64,{b64}"  # optional prefix, but safe

# 2) attach it as input.images and reference by name in your workflow
payload = {
    "input": {
        "workflow": {
            "1": {
                "inputs": {
                    "filename": "flux1-kontext-dev.safetensors"
                },
                "class_type": "UNETLoader",
                "_meta": {
                    "title": "UNETLoader"
                }
            },
            "2": {
                "inputs": {
                    "filename": "clip_l.safetensors"
                },
                "class_type": "DualCLIPLoader",
                "_meta": {
                    "title": "DualCLIPLoader"
                }
            },
            "3": {
                "inputs": {
                    "filename": "ae.safetensors"
                },
                "class_type": "VAELoader",
                "_meta": {
                    "title": "VAELoader"
                }
            },
            "4": {
                "inputs": {
                    "image": "input_image_1.png"
                },
                "class_type": "LoadImage",
                "_meta": {
                    "title": "LoadImage"
                }
            },
            "5": {
                "inputs": {
                    "pixels": [
                        "10",
                        0
                    ],
                    "vae": [
                        "3",
                        0
                    ]
                },
                "class_type": "VAEEncode",
                "_meta": {
                    "title": "VAEEncode"
                }
            },
            "6": {
                "inputs": {
                    "samples": [
                        "13",
                        0
                    ],
                    "vae": [
                            "3",
                        0
                    ]
                },
                "class_type": "VAEDecode",
                "_meta": {
                    "title": "VAEDecode"
                }
            },
            "7": {
                "inputs": {
                    "text": "make cleavage disappear",
                    "clip": [
                        "2",
                        0
                    ]
                },
                "class_type": "CLIPTextEncode",
                "_meta": {
                    "title": "CLIPTextEncode"
                }
            },
            "8": {
                "inputs": {
                    "text": "",
                    "clip": [
                        "2",
                        0
                    ]
                },
                "class_type": "CLIPTextEncode",
                "_meta": {
                    "title": "CLIPTextEncode"
                }
            },
            "9": {
                "inputs": {
                    "conditioning": [
                        "7",
                        0
                    ],
                    "latent": [
                        "5",
                        0
                    ]
                },
                "class_type": "ReferenceLatent",
                "_meta": {
                    "title": "ReferenceLatent"
                }
            },
            "10": {
                "inputs": {
                    "text": "bicubic",
                    "image": [
                        "4",
                        0
                    ]
                },
                "class_type": "ImageScaleToTotalPixels",
                "_meta": {
                    "title": "ImageScaleToTotalPixels"
                }
            },
            "11": {
                "inputs": {
                    "filename": "kontext/remove_cleavage_000003750.safetensors",
                    "model": [
                        "1",
                        0
                    ]
                },
                "class_type": "LoraLoaderModelOnly",
                "_meta": {
                    "title": "LoraLoaderModelOnly"
                }
            },
            "12": {
                "inputs": {
                    "value": 2.5,
                    "conditioning": [
                        "9",
                        0
                    ]
                },
                "class_type": "FluxGuidance",
                "_meta": {
                    "title": "FluxGuidance"
                }
            },
            "13": {
                "inputs": {
                    "seed": 833844889840300,
                    "steps": 20,
                    "cfg": 1,
                    "sampler_name": "euler",
                    "scheduler": "simple",
                    "denoise": 1,
                    "model": [
                        "11",
                        0
                    ],
                    "positive": [
                        "12",
                        0
                    ],
                    "negative": [
                        "8",
                        0
                    ],
                    "latent_image": [
                        "5",
                        0
                    ]
                },
                "class_type": "KSampler",
                "_meta": {
                    "title": "KSampler"
                }
            },
            "14": {
                "inputs": {
                    "images": [
                        "6",
                        0
                    ]
                },
                "class_type": "PreviewImage",
                "_meta": {
                    "title": "PreviewImage"
                }
            }, 
            "40": {
                "inputs": {
                    "filename_prefix": "ComfyUI",
                    "images": ["6", 0]
                },
                "class_type": "SaveImage",
                "_meta": {
                    "title": "Save Image"
                }
            }            
    },
        "images": [
            {
                "name": "input_image_1.png",
                "image": data_uri
            }
        ]
    }
}

resp = requests.post(url, headers=headers, json=payload)
resp.raise_for_status()
out = resp.json()

# 3) decode the first output image (if returned as base64)
img_b64 = out["output"]["images"][0]["data"]
with open("out.png", "wb") as f:
    f.write(base64.b64decode(img_b64))

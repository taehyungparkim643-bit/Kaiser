import asyncio
import httpx
import os
import logging

log = logging.getLogger(__name__)

async def fc_hardsub_remote(api_key: str, video_url: str, subtitle_url: str, output_dir: str, file_name: str) -> str:
    """Envoie la vidéo et le sous-titre à FreeConvert et attend le fichier final."""
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "url": video_url,
        "export": True,
        "convert": {
            "target_format": "mp4",
            "options": {
                "video_codec": "h264",
                "crf": "23",
                "add_subtitle": "upload",
                "subtitle_file": subtitle_url,
                "subtitle_mode": "hard"
            }
        }
    }
    
    async with httpx.AsyncClient() as client:
        res = await client.post("https://freeconvert.com", headers=headers, json=payload)
        res.raise_for_status()
        job_id = res.json().get("id")
        
        while True:
            await asyncio.sleep(10)
            status_res = await client.get(f"https://freeconvert.com{job_id}", headers=headers)
            status_data = status_res.json()
            status = status_data.get("status")
            print(f"[FreeConvert] Statut de la tâche : {status}")
            
            if status == "completed":
                export_url = status_data.get("export", {}).get("url")
                if not export_url:
                    raise RuntimeError("Lien d'export FreeConvert introuvable.")
                
                output_path = os.path.join(output_dir, f"[FC-Hardsub]_{file_name}.mp4")
                download_res = await client.get(export_url)
                with open(output_path, "wb") as f:
                    f.write(download_res.content)
                return output_path
                
            elif status in ["failed", "cancelled"]:
                raise RuntimeError(f"Échec FreeConvert : {status}")

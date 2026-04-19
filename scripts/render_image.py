#!/usr/bin/env python3
import argparse
import json
from pathlib import Path


def load_runtime(skill_dir: Path):
    runtime_path = skill_dir / 'config' / 'runtime.json'
    if runtime_path.exists():
        try:
            return json.loads(runtime_path.read_text(encoding='utf-8'))
        except Exception:
            pass
    example_path = skill_dir / 'config' / 'runtime.example.json'
    return json.loads(example_path.read_text(encoding='utf-8'))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--size', default='1024x1792')
    parser.add_argument('--count', type=int, default=1)
    parser.add_argument('--prompt-file', default='')
    args = parser.parse_args()

    skill_dir = Path(__file__).resolve().parents[1]
    runtime = load_runtime(skill_dir)
    cfg = runtime.get('image_generation', {})
    mode = cfg.get('mode', 'direct_prompt')
    size = cfg.get('size', args.size)
    count = int(cfg.get('count', args.count))

    prompt_text = ''
    if args.prompt_file:
        p = Path(args.prompt_file)
        if p.exists():
            prompt_text = p.read_text(encoding='utf-8').strip()

    if not prompt_text:
        prompt_text = '一张高奢现房楼盘朋友圈配图，真实摄影质感，禁止文字、logo、水印。'

    direct_message = (
        f"给我生成图片。\n"
        f"{prompt_text}\n"
        f"尺寸：{size}\n"
        f"张数：{count}\n"
        f"要求：真实摄影质感，禁止文字、logo、水印。"
    )

    result = {
        'ok': True,
        'mode': mode,
        'size': size,
        'count': count,
        'direct_message': direct_message,
        'direct_prefix': '给我生成图片。',
        'fallback_notice': '若当前本地大模型未成功出图，则保留主图提示词、备选图提示词、负面词，并提示用户可直接发给豆包生成图片。'
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()

# pairwise-image-crop-gesture

## 领域

应用开发

## 主题

图片裁剪手势与导出一致性

## 说明

缩放按图片坐标系、边界按图像约束、导出按预览一致性。

## 目录

- `mobile/__init__.py`
- `mobile/imgcrop.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_imgcrop.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。

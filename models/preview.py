"""Run python models/preview.py with trimesh, numpy and fast-simplification installed."""
from pathlib import Path

import fast_simplification
import numpy as np
import trimesh

root = Path(__file__).resolve().parent
parts = {
    "transmitter": {"body": 310, "cover": 740},
    "receiver": {"back": 160, "body": 410, "spacer": 250, "display-cover": 730},
}


def xyz(vector):
    return " ".join(f"{n:.3f}".rstrip("0").rstrip(".") for n in vector)


def preview():
    yield "solid ISKRa"
    for device, budgets in parts.items():
        meshes = []
        for name, count in budgets.items():
            part = trimesh.load(root / device / f"{name}.stl")
            if device == "transmitter":
                # Both covers face +Z in the viewer.
                part.apply_transform(np.diag([1, -1, -1, 1]))
            meshes.append(part)
        assembly = trimesh.util.concatenate(meshes)
        assembly.export(root / f"{device}.stl")

        # Keep each device's original part alignment and put both backs at Z=0.
        offset = -assembly.bounds.mean(axis=0)
        offset[0] += -62 if device == "transmitter" else 90
        offset[2] = -assembly.bounds[0, 2]
        for mesh, count in zip(meshes, budgets.values()):
            vertices, faces = fast_simplification.simplify(
                mesh.vertices, mesh.faces, target_count=count
            )
            small = trimesh.Trimesh(np.round(vertices + offset, 2), faces)
            for triangle, normal in zip(small.triangles, small.face_normals):
                if not normal.any():
                    continue
                yield "facet normal " + xyz(normal)
                yield "outer loop"
                for vertex in triangle:
                    yield "vertex " + xyz(vertex)
                yield "endloop"
                yield "endfacet"
    yield "endsolid ISKRa"


if __name__ == "__main__":
    path = root.parent / "README.md"
    original = path.read_text(encoding="utf-8")
    before, after = original.split("```stl\n", 1)
    after = after.split("\n```", 1)[1]
    panel = "\n".join(preview())
    path.write_text(f"{before}```stl\n{panel}\n```{after}", encoding="utf-8", newline="\n")

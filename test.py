import drjit as dr
import mitsuba as mi

# 0. Посмотреть доступные виды (устройства) рендера
mi.variant()

# 1. Устанавливаем вариант для работы на GPU
# mi.set_variant('cuda_ad_rgb')  # видимый спектр
# mi.set_variant('cuda_ad_spectral')  # весь спектр
mi.set_variant("scalar_rgb")  # весь спектр

# 2. Создаем простейшую сцену: сфера на плоскости под одним источником света
scene = mi.load_dict(
    {
        "type": "scene",
        "integrator": {"type": "path", "max_depth": 80},
        "sensor": {
            "type": "perspective",
            "to_world": mi.ScalarTransform4f.look_at(
                origin=[0, 4, 12], target=[0, 0, 0], up=[0, 2, 0]
            ),
            "film": {
                "type": "hdrfilm",
                "width": 2560,
                "height": 1440,
            },
        },
        # 1. МАЛЕНЬКИЙ ЯРКИЙ ИСТОЧНИК СВЕТА (даст четкие тени и блики)
        "light_panel": {
            "type": "rectangle",
            # Пластинка
            "to_world": mi.ScalarTransform4f.translate([2, 5, 2])
            .rotate([1, 0, 0], 90)
            .scale(0.5),
            "emitter": {
                "type": "area",
                "radiance": {
                    "type": "uniform",
                    "value": 50.0,
                },  # Большая яркость для контраста
            },
        },
        # Свет отовсюду
        # "light": {
        #     "type": "constant",
        #     "radiance": {
        #         "type": "uniform", # Просто и надежно для теста
        #         "value": 1
        #     }
        # },
        "floor": {
            "type": "rectangle",
            "to_world": mi.ScalarTransform4d.rotate([1, 0, 0], -90)
            .scale([15, 15, 2])
            .translate([0, -1, 0]),
            "bsdf": {
                "type": "diffuse",
                "reflectance": {"type": "rgb", "value": [0.3, 0.3, 0.3]},
            },
        },
        # 3. МЕДНЫЙ ШАР (для блика)
        "metal_sphere2": {
            "type": "sphere",
            "center": [0.0, 1, -0.5],
            "radius": 1,
            "bsdf": {"type": "conductor", "material": "cu"},
        },
        "glass_sphere_big": {
            "type": "sphere",
            "center": [-3, 0.4, 0.5],
            "radius": 1.4,
            "bsdf": {"type": "dielectric", "int_ior": "bk7"},
        },
        "glass_sphere_small": {
            "type": "sphere",
            "center": [1.5, 0.5, 0.5],
            "radius": 0.6,
            "bsdf": {"type": "dielectric", "int_ior": 1.62},
        },
        "metal_sphere": {
            "type": "sphere",
            "center": [0.6, 0.6, 2],
            "radius": 0.4,
            "bsdf": {"type": "conductor", "material": "cu"},
        },
    }
)

# 3. Рендерим
print("Начинаю рендер на RTX 4060 Ti...")
image = mi.render(
    scene, spp=32
)  # spp - количество сэмплов, чем больше, тем дольше нагрузка
print("Рендер окончен!")

# 4. Сохраняем результат
mi.util.write_bitmap("result.png", image)
print("Результат сохранен в result.png")

target_include_directories(app PRIVATE ${CMAKE_CURRENT_SOURCE_DIR}/dts)

target_sources_ifdef(CONFIG_ZMK_BEHAVIOR_LONG_PRESS app PRIVATE
    src/behavior_long_press.c
)

if ((NOT CONFIG_ZMK_SPLIT) OR CONFIG_ZMK_SPLIT_ROLE_CENTRAL)
    target_sources_ifdef(CONFIG_ZMK_BEHAVIOR_CAPS_UNTIL_DELIMITER app PRIVATE
        src/behavior_caps_until_delimiter.c
    )
    target_sources_ifdef(CONFIG_ZMK_BEHAVIOR_HYPER_GUARD app PRIVATE
        src/behavior_hyper_guard.c
    )
endif()

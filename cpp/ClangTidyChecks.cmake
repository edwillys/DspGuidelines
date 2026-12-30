# Adds a target that runs clang-tidy on every source with the settings next to this file.
#   HEADER_FILTER  regular expression for the headers to report
#   SOURCES        absolute paths of the sources to analyze
#   ENFORCED       the sources whose numbers must all be named; other findings are advisory
#   DEPENDENCIES   targets that generate headers
function(add_clang_tidy_target target)
    cmake_parse_arguments(PARSE_ARGV 1 arg "" "HEADER_FILTER" "SOURCES;ENFORCED;DEPENDENCIES")
    find_program(CLANG_TIDY NAMES clang-tidy clang-tidy-18)
    if(NOT CLANG_TIDY OR NOT CMAKE_EXPORT_COMPILE_COMMANDS)
        return()
    endif()

    # One command per source lets the build tool analyze them in parallel. The outputs are never
    # written, so every run checks every source.
    set(checks)
    foreach(source IN LISTS arg_SOURCES)
        file(RELATIVE_PATH source_name "${PROJECT_SOURCE_DIR}" "${source}")
        string(MAKE_C_IDENTIFIER "${target}-${source_name}" check)
        set(enforced_checks)
        if(source IN_LIST arg_ENFORCED)
            set(enforced_checks --warnings-as-errors=readability-magic-numbers)
        endif()
        add_custom_command(OUTPUT "${check}"
            COMMAND "${CLANG_TIDY}" -p "${CMAKE_BINARY_DIR}"
                "--config-file=${CMAKE_CURRENT_FUNCTION_LIST_DIR}/.clang-tidy"
                "--header-filter=${arg_HEADER_FILTER}" ${enforced_checks} "${source}"
            DEPENDS ${arg_DEPENDENCIES}
            COMMENT "Analyzing ${source_name}"
            VERBATIM)
        set_source_files_properties("${check}" PROPERTIES SYMBOLIC TRUE)
        list(APPEND checks "${check}")
    endforeach()
    add_custom_target(${target} DEPENDS ${checks})
endfunction()

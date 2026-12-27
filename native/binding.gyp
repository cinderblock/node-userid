{
    "targets": [
        {
            "target_name": "userid",
            "sources": ["userid.cc"],
            # Enables C++ exceptions everywhere (cflags, Xcode, MSVC) the way node-addon-api expects
            "dependencies": ["<!(node -p \"require('node-addon-api').targets\"):node_addon_api_except"],
            # The oldest Node-API version that has everything we use. One binary then loads on every Node.js version.
            #
            # NODE_API_SWALLOW_UNTHROWABLE_EXCEPTIONS: when a worker thread is terminated with lookups in flight, its
            # promises can't be settled and errors can't be thrown any more. Without this, node-addon-api turns that
            # into an uncaught C++ exception, which aborts the whole process.
            "defines": ["NAPI_VERSION=8", "NODE_API_SWALLOW_UNTHROWABLE_EXCEPTIONS"],
            # Optimize for size and keep only what the entry point needs: every lookup is a system call, so Node.js's
            # default -O3 has little to speed up here and makes the binaries much bigger.
            "cflags_cc": [
                "-std=c++17",
                "-Os",
                "-fvisibility=hidden",
                "-fvisibility-inlines-hidden",
                "-ffunction-sections",
                "-fdata-sections",
            ],
            "ldflags": ["-Wl,--gc-sections"],
            "xcode_settings": {
                "CLANG_CXX_LANGUAGE_STANDARD": "c++17",
                "MACOSX_DEPLOYMENT_TARGET": "11.0",
                "GCC_SYMBOLS_PRIVATE_EXTERN": "YES",
                "GCC_INLINES_ARE_PRIVATE_EXTERN": "YES",
                "DEAD_CODE_STRIPPING": "YES",
            },
            "configurations": {
                # Node.js sets -O3 per configuration, which would win over a target-wide setting
                "Release": {"xcode_settings": {"GCC_OPTIMIZATION_LEVEL": "s"}},
            },
            # libstdc++ stays dynamically linked: Node.js itself already needs a newer one than we do.
            # Linking it statically made the binaries 5x bigger and pulled in newer glibc symbols.
            # scripts/check-prebuilds.sh enforces the symbol versions the Linux binaries may need.
        },
    ],
}
